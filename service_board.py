import pyxel
from order import Order


class ServiceBoard:

    def __init__(self, service_data: dict):

        self.waiting_orders: list[Order] = []

        self.score = service_data.get("initial_score")
        self.failures = service_data.get("initial_failures")
        self.time_left = service_data.get("duration")

        self.max_waiting_orders = service_data.get("max_waiting_orders")
        self.max_failures = service_data.get("max_failures")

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
            self.score+=order.points
            self.remove_order(order)

    def lose_order(self, order :Order):
            if order in self.waiting_orders:
                self.score=max(0, self.score-order.penalty)
                self.failures+=1
                self.remove_order(order)

    def register_failure(self):
        self.failures += 1

    @property
    def game_over(self) -> bool:
        return self.failures >= self.max_failures  

    def draw(self):
        #the background for the service board
        pyxel.rect(0, 0, 192, 32, 1)

        #waiting orders
        for position in range(len(self.waiting_orders)):
            order = self.waiting_orders[position]

            # Calculating the horizontal position of each order
            x = position * 32

            #picking the sprite according to the recipe
            if order.recipe_name == "gazpacho":
                image = (0, 16, 48, 16, 16)
                name = "Gaz"
            elif order.recipe_name == "spanish_omelette":
                image = (0, 32, 48, 16, 16)
                name = "Ome"
            else:
                image = (0, 48, 48, 16, 16)
                name = "Egg"

            #the dish icon and its short name
            pyxel.blt(x + 8, 0, *image, 0)
            pyxel.text(x + 8, 20, name, 7)

        #the score icon and value
        pyxel.blt(100, 0, 0, 64, 80, 16, 16, 0)
        pyxel.text(118, 5, str(self.score), 7)

        #the failure icon and value
        pyxel.blt(100, 16, 0, 32, 80, 16, 16, 0)
        pyxel.text(118, 21, str(self.failures), 7)

        #the clock icon and remaining service time
        pyxel.blt(148, 0, 0, 48, 80, 16, 16, 0)
        pyxel.text(166, 5, str(self.time_left), 7)   
