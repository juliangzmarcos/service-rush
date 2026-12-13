import random
from order import Order
from dish import Dish


class ServiceBoard:
    """This class manages customer orders, the service timer, the score, failures and game levels"""

    def __init__(self, service_data: dict, recipes: dict, fps: int):
        """Initializes the service board with the game settings and starting values."""

        self.__waiting_orders: list[Order] = []

        self.__score = service_data.get("initial_score")
        self.__failures = service_data.get("initial_failures")
        self.__time_left = service_data.get("duration")

        self.__max_waiting_orders = service_data.get("max_waiting_orders")
        self.__max_failures = service_data.get("max_failures")

        self.__recipes = recipes
        self.__fps = fps
        self.__duration = service_data.get("duration")
        self.__orders_per_level = service_data.get("orders_per_level")
        self.__first_order_delay = service_data.get("first_order_delay")

        self.__frame_counter = 0
        self.__seconds_passed = 0
        self.__orders_generated = 0

        self.__level = 1

    @property
    def waiting_orders(self) -> list:
        """Returns the list of orders currently waiting to be completed"""
        return self.__waiting_orders

    @property
    def score(self) -> int:
        """Returns the player's current score"""
        return self.__score

    @property
    def failures(self) -> int:
        """Returns the number of failed orders"""
        return self.__failures

    @property
    def time_left(self) -> int:
        """Returns the time left for the service"""
        return self.__time_left

    @property
    def max_waiting_orders(self) -> int:
        """Returns the maximum number of orders that can be waiting at once"""
        return self.__max_waiting_orders

    @property
    def max_failures(self) -> int:
        """Returns the number of failures allowed"""
        return self.__max_failures

    @property
    def game_over(self) -> bool:
        """Checks whether the maximum number of failures has been reached, in which case the game ends"""
        return self.__failures >= self.__max_failures

    @property
    def service_finished(self)->bool:
        """Checks whether the service has ended because of time or failures"""
        return self.__time_left == 0 or self.game_over

    @property
    def level(self) -> int:
        """Returns the current game level"""
        return self.__level

    def add_order(self, order:Order):
        """Adds a new order to the service board if there is available space."""
        if not isinstance(order, Order):
            raise TypeError("only order onjects can be added")
        elif len(self.waiting_orders) >= self.max_waiting_orders:
            raise ValueError("The service board is maxed out")
        else:
            self.waiting_orders.append(order)

    def remove_order(self, order:Order):
        """Removes an order from the list of waiting orders"""
        if order in self.waiting_orders:
            self.waiting_orders.remove(order)

    def order_complete(self, order :Order):
        """Adds the order's points to the score and removes the completed order from the waiting ones"""
        if order in self.waiting_orders:
            self.__score+=order.points
            self.remove_order(order)

    def lose_order(self, order :Order):
            """Applies the penalty and records a failure when an order is lost."""
            if order in self.waiting_orders:
                self.__score=max(0, self.__score-order.penalty)
                self.__failures+=1
                self.remove_order(order)

    def register_failure(self):
        """Increases the num of failures by one"""
        self.__failures += 1

    def update(self):
        """Updates the service timer, waiting orders and generation of new orders."""
        # Stop updating the service if the time has run out or the maximum failures have been reached
        if self.service_finished:
            return
        # Only update the service timer once every second, based on the game's fps        
        self.__frame_counter +=1
        if self.__frame_counter%self.__fps==0:
            self.__seconds_passed+=1
            self.__time_left=max(0, self.__duration - self.__seconds_passed)
            if self.__time_left == 0:
                # Clear the remaining orders when the service time ends.
                self.__waiting_orders = []
                return

            #decreases the remaining time of every waiting order.
            for order in self.waiting_orders.copy():
                order.time_left -= 1

                if order.time_left == 0:
                    #if an order that reaches zero seconds is lost and causes a penalty
                    self.lose_order(order)
                    if self.game_over:
                        return
            #stops generating orders if the maximum number of failures is reached.
            if self.game_over:
                return

            #the following is to generate new orders at the set intervals
            if self.__orders_generated < self.__orders_per_level + self.__level - 1:
                interval = (self.__duration - self.__first_order_delay) / (self.__orders_per_level + self.__level - 1)
                next_order_time = self.__first_order_delay + self.__orders_generated * interval

                if self.__seconds_passed >= next_order_time:
                #Generate an order only when the scheduled time has been reached and there is space
                    if len(self.waiting_orders)<self.max_waiting_orders:
                        recipe_name = random.choice(list(self.__recipes.keys()))
                        order = Order(recipe_name, self.__recipes[recipe_name])
                        self.add_order(order)
                        self.__orders_generated += 1

    def order_match(self, dish: Dish) -> Order:
        """Checks whether a prepared dish matches one of the waiting orders"""
        if not isinstance(dish, Dish):
            raise TypeError("The first argument must be a Dish object")
        #an empty dish or a dish that has not been prepared cannot match an order.
        if not dish.dish_full or dish.preparation is None:
            return None
        
        for order in self.waiting_orders:
            if order.recipe_name==dish.preparation:
                return order

        return None

    def deliver_dish(self, dish: Dish):
        """checks a delivered dish and completes its matching order or registers a failure."""
        if not isinstance(dish, Dish):
            raise TypeError("The argument must be a Dish object")

        order=self.order_match(dish)
        #Complete the matching order if one is found, otherwise, register a failure
        if order is not None:
            self.order_complete(order)          
        else: 
            self.register_failure()

    def bin_dish(self, dish: Dish):
        """Empties a dish without registering a failure."""
        if not isinstance(dish, Dish):
            raise TypeError("Should be a Dish object")

        dish.empty_dish()

    def start_next_level(self):
        """Starts the next level by resetting the service timer and order list"""
        #Does not start another level if the game is already over
        if self.game_over:
            return

        #Reseting the service and order counters while keeping the score and failures
        self.__level += 1
        self.__waiting_orders = []
        self.__time_left = self.__duration
        self.__frame_counter = 0
        self.__seconds_passed = 0
        self.__orders_generated = 0

