from abc import ABC, abstractmethod
from typing import Union

from patterns.factory_method import (
    DessertFactory,
    DrinkFactory,
    FoodFactory,
    FriedEggsFactory,
    WaterFactory,
    BurgerFactory,
)
from patterns.strategy import (
    PriceStrategy,
    PriceProcessor,
    WithTax,
    WithoutTax,
    Discounted,
)


class MealPackageFactory(ABC):
    """
    Abstract Factory for constructing a complete meal package.

    This factory defines the interface for creating *families of related products*
    (food, drink, dessert) using their corresponding Factory Method classes.

    Each concrete factory determines:
        - which FoodFactory should be used,
        - which DrinkFactory should be used,
        - which DessertFactory should be used,
        - what the final package price will be.

    The purpose of this abstraction is to ensure that all items produced together
    belong to the same logical "family" or "theme" (e.g., Economy Meal, Premium Meal),
    without exposing the creation logic to the client.
    """

    def __init__(self, strategy_processor: PriceProcessor):
        self.strategy_processor = strategy_processor

    @abstractmethod
    def get_food_factory(self) -> FoodFactory:
        """
        Return the food factory responsible for creating the food item
        of this meal package.

        Returns:
            FoodFactory: A concrete factory capable of creating a specific food.
        """
        pass

    @abstractmethod
    def get_drink_factory(self) -> DrinkFactory:
        """
        Return the drink factory responsible for creating the drink item
        of this meal package.

        Returns:
            DrinkFactory: A concrete factory capable of creating a specific drink.
        """
        pass

    @abstractmethod
    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return the dessert factory responsible for creating the dessert item
        of this meal package.

        Returns:
            DessertFactory or None
        """
        pass

    @abstractmethod
    def get_package_price(self) -> float:
        """
        Return the final total price of the entire meal package.

        Unlike product factories (food/drink/dessert), this method is not a factory.
        Instead, it provides the pricing policy chosen by the concrete Abstract Factory.

        Returns:
            float: Total price defined by this meal configuration.
        """
        raise NotImplementedError

    def create_package(self):
        """
        Create a complete meal package using the factories selected
        by the concrete implementation.

        This method coordinates all sub-factories:
            - builds the food item,
            - builds the drink item,
            - builds the dessert item,
            - retrieves the package price.

        Returns:
            dict: A fully constructed package containing:
                - "food":    created food object
                - "drink":   created drink object
                - "dessert": created dessert object
                - "total_price": final price of the package

        This method acts as the "director" and ensures the entire family
        of products comes from the same concrete Abstract Factory.
        """

        food = self.get_food_factory().create_food()
        drink = self.get_drink_factory().create_drink()
        dessert = self.get_dessert_factory().create_dessert()

        total_price = self.get_package_price()

        return {
            "food": food,
            "drink": drink,
            "dessert": dessert,
            "total_price": total_price,
        }


class EconomicPackage(MealPackageFactory):
    """
    Concrete meal package factory representing the 'Economic' package.

    This class implements the Abstract Factory pattern by producing a
    predefined family of related products: food, drink, and optionally dessert.
    The EconomicPackage defines low‑cost items (fried eggs + water) and
    delegates pricing logic to the injected PriceProcessor strategy.

    Parameters
    ----------
    strategy_processor : PriceProcessor
        Strategy context responsible for determining the final price of the
        package. The processor applies pricing logic (tax, discount, etc.)
        to the base sum of product prices.

    Notes
    -----
    - This factory does **not** create the actual Food/Drink objects during
      price calculation. Instead, it uses the price stored inside each factory
      (FoodFactory, DrinkFactory) to avoid unnecessary product instantiation.
    - Dessert is not included in this package and therefore returns `None`.
    """

    def __init__(self, strategy_processor: PriceProcessor):
        """
        Initialize the EconomicPackage with the given pricing strategy.

        Parameters
        ----------
        strategy_processor : PriceProcessor
            Strategy context responsible for computing the final package price.
        """
        self.strategy_processor = strategy_processor

    def get_package_price(self) -> float:
        """
        Compute the final price of the economic package.

        The method retrieves the price of the food and drink factories,
        sums them, and applies the injected pricing strategy through
        `strategy_processor.process_pricing`.

        Returns
        -------
        float
            Final processed price of the economic package.
        """
        food_price = self.get_food_factory().price
        drink_price = self.get_drink_factory().price
        return self.strategy_processor.process_pricing(food_price + drink_price)

    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return None because the Economic package does not include a dessert.

        Returns
        -------
        DessertFactory or None
            Always returns None.
        """
        return None

    def get_drink_factory(self) -> DrinkFactory:
        """
        Create and return the drink factory used in the Economic package.

        Returns
        -------
        DrinkFactory
            Factory that produces the drink item of this package.
        """
        return WaterFactory(name="Water", price=0.5)

    def get_food_factory(self) -> FoodFactory:
        """
        Create and return the food factory used in the Economic package.

        Returns
        -------
        FoodFactory
            Factory that produces the food item of this package.
        """
        return BurgerFactory(name="big mac", price=2)
