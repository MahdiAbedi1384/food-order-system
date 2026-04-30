from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Union, Self

from patterns.abstract_factory import MealPackageFactory
from patterns.factory_method import DessertFactory, DrinkFactory, FoodFactory
from patterns.strategy import PaymentProcessor, PaymentStrategy
from models.order import Order



class AbstractOrderBuilder(ABC):
    """
    Abstract builder defining the interface for constructing an Order.
    """

    @abstractmethod
    def set_customer_full_name(self, customer_full_name: str) -> Self:
        raise NotImplementedError

    @abstractmethod
    def set_customer_phone(self, customer_phone: str) -> Self:
        raise NotImplementedError

    @abstractmethod
    def set_customer_full_address(self, customer_full_address: str) -> Self:
        raise NotImplementedError

    @abstractmethod
    def set_payment_strategy(self, payment_strategy: PaymentStrategy) -> Self:
        raise NotImplementedError

    @abstractmethod
    def add(self, item: object) -> Self:
        raise NotImplementedError

    @abstractmethod
    def build(self) -> Order:
        raise NotImplementedError


FactoryType = Union[
    FoodFactory,
    DrinkFactory,
    DessertFactory,
    MealPackageFactory,
]


class OrderBuilder(AbstractOrderBuilder):
    """
    Concrete implementation of the Order Builder.
    """

    def __init__(self) -> None:
        self.order: Order = Order()

    def set_customer_full_name(self, name: str) -> Self:
        """
        Set the customer full name.
        :param name: The customer full name.
        """
        self.order.customer_full_name = name
        return self

    def set_customer_phone(self, phone: str) -> Self:
        """
        Set the customer phone number.
        :param phone: The customer phone number.
        """
        self.order.customer_phone = phone
        return self

    def set_customer_full_address(self, address: str) -> Self:
        """
        Set the customer full address.
        :param address: The customer full address.
        """
        self.order.customer_full_address = address
        return self

    def set_payment_strategy(self, payment_strategy: PaymentStrategy) -> Self:
        """
        Set the payment strategy.
        :param payment_strategy: Payment strategy.
        """
        self.order.payment_processor = PaymentProcessor(payment_strategy)
        return self

    def add(self, obj: FactoryType) -> Self:
        """
        Accepts different factory types and adds produced items to the order.
        """

        if isinstance(obj, FoodFactory):
            product = obj.cook()
            self.order.items.append(product)

        elif isinstance(obj, DrinkFactory):
            product = obj.serve()
            self.order.items.append(product)

        elif isinstance(obj, DessertFactory):
            product = obj.serve()
            self.order.items.append(product)

        elif isinstance(obj, MealPackageFactory):
            package = obj.create_package()

            self.order.items.append(package["food"])
            self.order.items.append(package["drink"])

            if package["dessert"]:
                self.order.items.append(package["dessert"])

        else:
            raise ValueError("Unsupported object type")

        return self

    def build(self) -> Order:
        """
        Builds the Order.
        Returns:
            Order: The Order built.
        """
        base_price: float = sum(item.price for item in self.order.items)

        if self.order.payment_processor:
            pay = self.order.payment_processor.process_payment(base_price)
            self.order.total_price = pay.amount + pay.fee
        else:
            self.order.total_price = base_price

        result: Order = self.order
        self.order = Order()
        return result
