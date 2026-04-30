from abc import ABC, abstractmethod
from typing import Union

from patterns.factory_method import (
    DessertFactory,
    DrinkFactory,
    FoodFactory,
    FriedEggsFactory,
    WaterFactory,
    BurgerFactory,
    PizzaFactory,
    JellyFactory,
    JuiceFactory,
    CakeFactory,
    OmeletFactory,
    TeaFactory,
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
    Abstract factory responsible for producing a family of related
    product factories (food, drink, dessert).

    Concrete subclasses define which specific factories belong to
    a particular meal package.

    The common pricing logic is implemented here to avoid duplication
    across subclasses.
    """

    def __init__(self, strategy_processor: PriceProcessor):
        """
        Initialize the package factory with a pricing strategy.

        Parameters
        ----------
        strategy_processor : PriceProcessor
            Strategy responsible for calculating the final price.
        """
        self.strategy_processor = strategy_processor

    @abstractmethod
    def get_food_factory(self) -> FoodFactory:
        """Return the factory responsible for creating the food item."""
        pass

    @abstractmethod
    def get_drink_factory(self) -> DrinkFactory:
        """Return the factory responsible for creating the drink item."""
        pass

    @abstractmethod
    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return the dessert factory if the package includes dessert,
        otherwise return None.
        """
        pass

    def get_package_price(self) -> float:
        """
        Calculate the final package price.

        The base price is obtained from the prices stored in the
        corresponding product factories. The pricing strategy is
        then applied to compute the final result.
        """
        total = 0

        food_factory = self.get_food_factory()
        drink_factory = self.get_drink_factory()
        dessert_factory = self.get_dessert_factory()

        if food_factory:
            total += food_factory.price

        if drink_factory:
            total += drink_factory.price

        if dessert_factory:
            total += dessert_factory.price

        return self.strategy_processor.process_pricing(total)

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
        dessert_factory = self.get_dessert_factory()
        dessert = dessert_factory.create_dessert() if dessert_factory else None

        total_price = self.get_package_price()

        return {
            "food": food,
            "drink": drink,
            "dessert": dessert,
            "total_price": total_price,
        }


class EconomicPackageFactory(MealPackageFactory):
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


class NormalPackageFactory(MealPackageFactory):
    """
    Concrete meal package factory representing the 'Normal' package.

    This factory produces a predefined combination of products:
    a cheese burger and mineral water. No dessert is included.

    Pricing logic is delegated to the injected PriceProcessor strategy,
    which applies tax, discount, or other pricing rules to the base price.

    Parameters
    ----------
    strategy_processor : PriceProcessor
        Strategy context responsible for calculating the final package price.
    """

    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return None since this package does not include dessert.
        """
        return None

    def get_drink_factory(self) -> DrinkFactory:
        """
        Return the drink factory for the Normal package.
        """
        return WaterFactory(name="mineral water", price=0.75)

    def get_food_factory(self) -> FoodFactory:
        """
        Return the food factory for the Normal package.
        """
        return BurgerFactory(name="cheese burger", price=4)


class ProPackageFactory(MealPackageFactory):
    """
    Concrete meal package factory representing the 'Pro' package.

    This factory produces a premium combination of products:
    pizza, grape juice, and orange jelly dessert.

    All pricing logic is delegated to the injected PriceProcessor strategy.
    """

    def get_food_factory(self) -> FoodFactory:
        """
        Return the food factory for the Pro package.
        """
        return PizzaFactory(name="pizza margarita", price=6)

    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return the dessert factory for the Pro package.
        """
        return JellyFactory(name="orange jelly", price=3)

    def get_drink_factory(self) -> DrinkFactory:
        """
        Return the drink factory for the Pro package.
        """
        return JuiceFactory(name="grape juice", price=4)


class LuxuryPackageFactory(MealPackageFactory):
    """
    Concrete meal package factory representing the 'Luxury' package.

    This package provides a high-end combination of products including
    premium food, drink, and dessert selections.

    The final price is calculated using the injected PriceProcessor strategy.
    """

    def get_food_factory(self) -> FoodFactory:
        """
        Return the food factory for the Luxury package.
        """
        return PizzaFactory(name="truffle pizza", price=12)

    def get_drink_factory(self) -> DrinkFactory:
        """
        Return the drink factory for the Luxury package.
        """
        return JuiceFactory(name="fresh pomegranate juice", price=6)

    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return the dessert factory for the Luxury package.
        """
        return CakeFactory(name="chocolate lava cake", price=8)

class BasicBreakfastPackageFactory(MealPackageFactory):
    """
    Concrete factory representing the 'Basic Breakfast' package.

    This breakfast package includes a light and simple combination:
    an omelet and a cup of tea. No dessert is included.

    Pricing behavior is delegated to the injected PriceProcessor strategy.
    """

    def get_food_factory(self) -> FoodFactory:
        """
        Return the food factory for the Basic Breakfast package.
        """
        return OmeletFactory(name="omelet", price=2.5)

    def get_drink_factory(self) -> DrinkFactory:
        """
        Return the drink factory for the Basic Breakfast package.
        """
        return TeaFactory(name="black tea", price=0.8)

    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return None since this breakfast does not include dessert.
        """
        return None

class DeluxeBreakfastPackageFactory(MealPackageFactory):
    """
    Concrete factory representing the 'Deluxe Breakfast' package.

    This breakfast package includes a premium combination of items:
    fried eggs, fresh orange juice, and a small slice of cake as dessert.

    Pricing logic is delegated to the injected PriceProcessor strategy.
    """

    def get_food_factory(self) -> FoodFactory:
        """
        Return the food factory for the Deluxe Breakfast package.
        """
        return FriedEggsFactory(name="fried eggs", price=3)

    def get_drink_factory(self) -> DrinkFactory:
        """
        Return the drink factory for the Deluxe Breakfast package.
        """
        return JuiceFactory(name="fresh orange juice", price=2.5)

    def get_dessert_factory(self) -> Union[DessertFactory, None]:
        """
        Return the dessert factory for the Deluxe Breakfast package.
        """
        return CakeFactory(name="vanilla sponge cake", price=2)
