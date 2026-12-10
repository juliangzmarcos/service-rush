import random
from order import Order
from dish import Dish


class ServiceBoard:

    def __init__(self, service_data: dict, recipes: dict, fps: int):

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
        return self.__waiting_orders

    @property
    def score(self) -> int:
        return self.__score

    @property
    def failures(self) -> int:
        return self.__failures

    @property
    def time_left(self) -> int:
        return self.__time_left

    @property
    def max_waiting_orders(self) -> int:
        return self.__max_waiting_orders

    @property
    def max_failures(self) -> int:
        return self.__max_failures

    @property
    def game_over(self) -> bool:
        return self.__failures >= self.__max_failures

    @property
    def service_finished(self)->bool:
        return self.__time_left == 0 or self.game_over

    @property
    def level(self) -> int:
        return self.__level

    def add_order(self, order:Order):
        if not isinstance(order, Order):
            raise TypeError("only order onjects can be added")
        elif len(self.waiting_orders) >= self.max_waiting_orders:
            raise ValueError("The service board is maxed out")
        else:
            self.waiting_orders.append(order)

    def remove_order(self, order:Order):
        if order in self.waiting_orders:
            self.waiting_orders.remove(order)

    def order_complete(self, order :Order):
        if order in self.waiting_orders:
            self.__score+=order.points
            self.remove_order(order)

    def lose_order(self, order :Order):
            if order in self.waiting_orders:
                self.__score=max(0, self.__score-order.penalty)
                self.__failures+=1
                self.remove_order(order)

    def register_failure(self):
        self.__failures += 1

    def update(self):
        #checks if the services is finished so it doesnt continue to generate orders and update time
        if self.service_finished:
            return

        self.__frame_counter +=1
        if self.__frame_counter%self.__fps==0:
            self.__seconds_passed+=1
            self.__time_left=max(0, self.__duration - self.__seconds_passed)
            if self.__time_left == 0:
                self.__waiting_orders = []
                return

            # Decrease the remaining time of every waiting order.
            for order in self.waiting_orders.copy():
                order.time_left -= 1

                if order.time_left == 0:
                    self.lose_order(order)
                    if self.game_over:
                        return
            # Stop generating orders if the maximum number of failures is reached.
            if self.game_over:
                return

            #the following is to generate new orders at the set intervals
            if self.__orders_generated < self.__orders_per_level + self.__level - 1:
                interval = (self.__duration - self.__first_order_delay) / (self.__orders_per_level + self.__level - 1)
                next_order_time = self.__first_order_delay + self.__orders_generated * interval

                if self.__seconds_passed >= next_order_time:

                    if len(self.waiting_orders)<self.max_waiting_orders:
                        recipe_name = random.choice(list(self.__recipes.keys()))
                        order = Order(recipe_name, self.__recipes[recipe_name])
                        self.add_order(order)
                        self.__orders_generated += 1

    def order_match(self, dish: Dish) -> Order:
        if not isinstance(dish, Dish):
            raise TypeError("The first argument must be a Dish object")

        if not dish.dish_full or dish.preparation is None:
            return None
        
        for order in self.waiting_orders:
            if order.recipe_name==dish.preparation:
                return order

        return None

    def deliver_dish(self, dish: Dish):
        if not isinstance(dish, Dish):
            raise TypeError("The argument must be a Dish object")

        order=self.order_match(dish)
        if order is not None:
            self.order_complete(order)          
        else: 
            self.register_failure()

    def bin_dish(self, dish: Dish):
        if not isinstance(dish, Dish):
            raise TypeError("Should be a Dish object")

        dish.empty_dish()

    def start_next_level(self):
        if self.game_over:
            return

        self.__level += 1
        self.__waiting_orders = []
        self.__time_left = self.__duration
        self.__frame_counter = 0
        self.__seconds_passed = 0
        self.__orders_generated = 0
