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
