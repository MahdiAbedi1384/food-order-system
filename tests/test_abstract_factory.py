import pytest

from patterns.abstract_factory import (
    EconomicPackageFactory,
    NormalPackageFactory,
    ProPackageFactory,
    LuxuryPackageFactory,
)

from patterns.factory_method import (
    BurgerFactory,
    PizzaFactory,
    WaterFactory,
    JuiceFactory,
    JellyFactory,
    CakeFactory,
)

from patterns.strategy import PriceProcessor, WithoutTax, WithTax


# -------------------------
# factory type tests
# -------------------------

def test_economic_factories_types():
    processor = PriceProcessor(WithoutTax())
    factory = EconomicPackageFactory(processor)

    assert isinstance(factory.get_food_factory(), BurgerFactory)
    assert isinstance(factory.get_drink_factory(), WaterFactory)
    assert factory.get_dessert_factory() is None


def test_pro_factories_types():
    processor = PriceProcessor(WithoutTax())
    factory = ProPackageFactory(processor)

    assert isinstance(factory.get_food_factory(), PizzaFactory)
    assert isinstance(factory.get_drink_factory(), JuiceFactory)
    assert isinstance(factory.get_dessert_factory(), JellyFactory)


def test_luxury_factories_types():
    processor = PriceProcessor(WithoutTax())
    factory = LuxuryPackageFactory(processor)

    assert isinstance(factory.get_food_factory(), PizzaFactory)
    assert isinstance(factory.get_drink_factory(), JuiceFactory)
    assert isinstance(factory.get_dessert_factory(), CakeFactory)


# -------------------------
# package creation tests
# -------------------------

def test_economic_package_creation():
    processor = PriceProcessor(WithoutTax())
    factory = EconomicPackageFactory(processor)

    package = factory.create_package()

    assert package["food"] is not None
    assert package["drink"] is not None
    assert package["dessert"] is None


def test_pro_package_creation():
    processor = PriceProcessor(WithoutTax())
    factory = ProPackageFactory(processor)

    package = factory.create_package()

    assert package["food"] is not None
    assert package["drink"] is not None
    assert package["dessert"] is not None


# -------------------------
# price calculation tests
# -------------------------

def test_economic_package_price():
    processor = PriceProcessor(WithoutTax())
    factory = EconomicPackageFactory(processor)

    price = factory.get_package_price()

    expected = (
        factory.get_food_factory().price +
        factory.get_drink_factory().price
    )

    assert price == expected


def test_pro_package_price():
    processor = PriceProcessor(WithoutTax())
    factory = ProPackageFactory(processor)

    price = factory.get_package_price()

    expected = (
        factory.get_food_factory().price +
        factory.get_drink_factory().price +
        factory.get_dessert_factory().price
    )

    assert price == expected


# -------------------------
# strategy integration test
# -------------------------

def test_strategy_changes_price():
    no_tax = PriceProcessor(WithoutTax())
    with_tax = PriceProcessor(WithTax())

    factory1 = EconomicPackageFactory(no_tax)
    factory2 = EconomicPackageFactory(with_tax)

    price_without_tax = factory1.get_package_price()
    price_with_tax = factory2.get_package_price()

    assert price_with_tax != price_without_tax
    assert price_with_tax > price_without_tax


# -------------------------
# full package integrity
# -------------------------

def test_package_contains_correct_keys():
    processor = PriceProcessor(WithoutTax())
    factory = ProPackageFactory(processor)

    package = factory.create_package()

    assert "food" in package
    assert "drink" in package
    assert "dessert" in package
    assert "total_price" in package
