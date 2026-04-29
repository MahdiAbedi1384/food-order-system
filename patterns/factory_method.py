from abc import ABC, abstractmethod
from dataclasses import dataclass


# =========================
# Food and Food Factories
# =========================

@dataclass
class Food(ABC):
    name: str
    price: float

    @abstractmethod
    def prepare(self) -> None:
        raise NotImplementedError


class Pizza(Food):
    def prepare(self) -> None:
        print(f"pizza {self.name} prepared")


class Burger(Food):
    def prepare(self) -> None:
        print(f"burger {self.name} prepared")


class Soup(Food):
    def prepare(self) -> None:
        print(f"soup {self.name} prepared")


class Salad(Food):
    def prepare(self) -> None:
        print(f"salad {self.name} prepared")


class Omelet(Food):
    def prepare(self) -> None:
        print(f"omelet {self.name} prepared")


class FriedEggs(Food):
    def prepare(self) -> None:
        print(f"fried eggs {self.name} prepared")


class FoodFactory(ABC):
    """
    Abstract Creator in the Factory Method pattern.
    Subclasses decide which concrete Food to create.
    """

    @abstractmethod
    def create_food(self) -> Food:
        """
        Factory Method:
        Returns a new Food instance.
        """
        raise NotImplementedError

    def cook(self) -> Food:
        """
        Template method that uses the factory method to
        create a Food object and then prepares it.
        """
        food = self.create_food()
        food.prepare()
        return food


class PizzaFactory(FoodFactory):
    """
    Concrete Creator for Pizza objects.
    Name and price are provided from outside (e.g. from menu or CLI).
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_food(self) -> Food:
        return Pizza(self.name, self.price)


class BurgerFactory(FoodFactory):
    """
    Concrete Creator for Burger objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_food(self) -> Food:
        return Burger(self.name, self.price)


class SoupFactory(FoodFactory):
    """
    Concrete Creator for Soup objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_food(self) -> Food:
        return Soup(self.name, self.price)


class SaladFactory(FoodFactory):
    """
    Concrete Creator for Salad objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_food(self) -> Food:
        return Salad(self.name, self.price)


class OmeletFactory(FoodFactory):
    """
    Concrete Creator for Omelet objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_food(self) -> Food:
        return Omelet(self.name, self.price)


class FriedEggsFactory(FoodFactory):
    """
    Concrete Creator for FriedEggs objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_food(self) -> Food:
        return FriedEggs(self.name, self.price)


# =========================
# Drink and Drink Factories
# =========================

@dataclass
class Drink(ABC):
    name: str
    price: float

    @abstractmethod
    def prepare(self) -> None:
        raise NotImplementedError


class Water(Drink):
    def prepare(self) -> None:
        print(f"drink {self.name} prepared")


class Juice(Drink):
    def prepare(self) -> None:
        print(f"drink {self.name} prepared")


class Coffee(Drink):
    def prepare(self) -> None:
        print(f"drink {self.name} prepared")


class Tea(Drink):
    def prepare(self) -> None:
        print(f"drink {self.name} prepared")


class DrinkFactory(ABC):
    """
    Abstract Creator for Drink objects.
    """

    @abstractmethod
    def create_drink(self) -> Drink:
        """
        Factory Method:
        Returns a new Drink instance.
        """
        raise NotImplementedError

    def serve(self) -> Drink:
        """
        Template method that uses the factory method to
        create a Drink object and then prepares it.
        """
        drink = self.create_drink()
        drink.prepare()
        return drink


class WaterFactory(DrinkFactory):
    """
    Concrete Creator for Water objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_drink(self) -> Drink:
        return Water(self.name, self.price)


class CoffeeFactory(DrinkFactory):
    """
    Concrete Creator for Coffee objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_drink(self) -> Drink:
        return Coffee(self.name, self.price)


class TeaFactory(DrinkFactory):
    """
    Concrete Creator for Tea objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_drink(self) -> Drink:
        return Tea(self.name, self.price)


class JuiceFactory(DrinkFactory):
    """
    Concrete Creator for Juice objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_drink(self) -> Drink:
        return Juice(self.name, self.price)


# =========================
# Dessert and Dessert Factories
# =========================

@dataclass
class Dessert(ABC):
    "Abstract Creator for Dessert objects."
    name: str
    price: float

    @abstractmethod
    def prepare(self) -> None:
        raise NotImplementedError


class Jelly(Dessert):
    def prepare(self) -> None:
        print(f"dessert {self.name} prepared")


class Cake(Dessert):
    def prepare(self) -> None:
        print(f"cake {self.name} prepared")


class DessertFactory(ABC):
    """
    Abstract Creator for Dessert objects.
    """

    @abstractmethod
    def create_dessert(self) -> Dessert:
        """
        Factory Method:
        Returns a new Dessert instance.
        """
        raise NotImplementedError

    def serve(self) -> Dessert:
        """
        Template method that uses the factory method to
        create a Dessert object and then prepares it.
        """
        dessert = self.create_dessert()
        dessert.prepare()
        return dessert


class CakeFactory(DessertFactory):
    """
    Concrete Creator for Cake objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_dessert(self) -> Dessert:
        return Cake(self.name, self.price)


class JellyFactory(DessertFactory):
    """
    Concrete Creator for Jelly objects.
    """

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def create_dessert(self) -> Dessert:
        return Jelly(self.name, self.price)
