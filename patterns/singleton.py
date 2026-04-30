import threading
from typing import List

from models.order import Order
from patterns.factory_method import Food


class SingletonMeta(type):
    """
    Thread-safe Singleton metaclass.
    Ensures only one instance of a class exists.
    """

    _instances: dict[type, object] = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]


class RestaurantManager(metaclass=SingletonMeta):
    """
    Central manager of the restaurant system.
    Stores menu items and orders.
    """

    def __init__(self) -> None:
        self.orders: List[Order] = []
        self.menu: List[Food] = []

    def add_order(self, order: Order) -> None:
        """"
        Add an order to the restaurant.
        :param order: The order to add to the restaurant.
        """
        self.orders.append(order)
        print(f"Order {order} added to the system.")

    def add_menu_item(self, menu: Food) -> None:
        """
        Add a menu item to the restaurant.
        :param menu: The menu item to add to the restaurant.
        """
        self.menu.append(menu)
        print(f"Menu {menu.name} with {menu.price} added to the system.")
