class Order:
    def __init__(self, order_id, address):
        self.id = order_id
        self.address = address
        self.status = "pending"
        self.courier = None

    def get_priority(self):
        return 2

class ExpressOrder(Order):
    def __init__(self, order_id, address):
        super().__init__(order_id, address)
        self.max_time = 30

    def get_priority(self):
        return 1

class RegularOrder(Order):
    def __init__(self, order_id, address):
        super().__init__(order_id, address)
        self.max_time = 60

    def get_priority(self):
        return 2

class Courier:
    def __init__(self, name, rating):
        self.name = name
        self.rating = rating
        self.is_free = True
        self.orders_delivered = 0
        self.current_order = None

    def can_take(self, order):
        if not self.is_free:
            return False
        if isinstance(order, ExpressOrder) and self.rating < 3:
            return False
        return True

    def assign(self, order):
        self.is_free = False
        self.current_order = order
        order.status = "assigned"
        order.courier = self
        print(f"Заказ {order.id} назначен курьеру {self.name}")

    def deliver(self):
        if self.current_order:
            print(f"Курьер {self.name} доставил заказ {self.current_order.id}")
            self.current_order.status = "delivered"
            self.orders_delivered += 1
            self.is_free = True
            self.current_order = None

class Delivery:
    def __init__(self):
        self.couriers = []
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

    def assign(self):
        pending_orders = [o for o in self.orders if o.status == "pending"]
        pending_orders.sort(key=lambda x: x.get_priority())

        for order in pending_orders:
            for courier in self.couriers:
                if courier.can_take(order):
                    courier.assign(order)
                    break

    def report(self):
        total_delivered = sum(c.orders_delivered for c in self.couriers)
        best_courier = max(self.couriers, key=lambda c: c.orders_delivered, default=None)
        
        print("\n--- Отчет системы ---")
        print(f"Всего доставлено: {total_delivered}")
        if best_courier:
            print(f"Курьер месяца: {best_courier.name} ({best_courier.orders_delivered} зак.)")

service = Delivery()

service.couriers.append(Courier("Иван", 5))
service.couriers.append(Courier("Петр", 2))

service.add_order(ExpressOrder(101, "ул. Ленина, 1"))
service.add_order(RegularOrder(102, "пр. Мира, 10"))
service.add_order(ExpressOrder(103, "ул. Садовая, 5"))

service.assign()

for courier in service.couriers:
    courier.deliver()

service.report()