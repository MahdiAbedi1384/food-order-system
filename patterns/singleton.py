import threading

from patterns.factory_method import Food


class SingletonMeta(type):
    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]

class RestaurantManager(metaclass=SingletonMeta):
    def __init__(self):
        self.orders = []
        self.menu = []

    def add_order(self, order):
        self.orders.append(order)
        print(f"Order {order.id} added to the system.")

    def add_menu(self, menu: Food):
        self.menu.append(menu)
        print(f"Menu {menu.get_name()} with {menu.get_price()} added to the system.")