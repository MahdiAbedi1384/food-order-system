import pytest

from patterns.builder import OrderBuilder
from patterns.factory_method import PizzaFactory, CoffeeFactory, CakeFactory
from patterns.abstract_factory import (
    EconomicPackageFactory,
    NormalPackageFactory,
    ProPackageFactory,
    LuxuryPackageFactory,
    BasicBreakfastPackageFactory,
    DeluxeBreakfastPackageFactory,
)
from patterns.strategy import PriceProcessor, WithoutTax


# ===============================
#   Customer information
# ===============================

def test_set_customer_information():
    builder = OrderBuilder()

    builder \
        .set_customer_full_name("Ali Akbari") \
        .set_customer_phone("09120000000") \
        .set_customer_full_address("Tehran, Vanak Square")

    order = builder.build()

    assert order.customer_full_name == "Ali Akbari"
    assert order.customer_phone == "09120000000"
    assert order.customer_full_address == "Tehran, Vanak Square"


# ===============================
#   Add Food (Factory Method)
# ===============================

def test_add_food_factory():
    builder = OrderBuilder()

    builder.add(PizzaFactory("pepperoni", 120))

    order = builder.build()

    assert len(order.items) == 1
    assert order.items[0].name == "pepperoni"
    assert order.items[0].price == 120
    assert order.total_price == 120


# ===============================
#   Add Drink (Factory Method)
# ===============================

def test_add_drink_factory():
    builder = OrderBuilder()

    builder.add(CoffeeFactory("latte", 50))

    order = builder.build()

    assert len(order.items) == 1
    assert order.items[0].name == "latte"
    assert order.items[0].price == 50
    assert order.total_price == 50


# ===============================
#   Add Dessert (Factory Method)
# ===============================

def test_add_dessert_factory():
    builder = OrderBuilder()

    builder.add(CakeFactory("chocolate", 70))

    order = builder.build()

    assert len(order.items) == 1
    assert order.items[0].name == "chocolate"
    assert order.items[0].price == 70
    assert order.total_price == 70


# ===============================
#   Add all MealPackage factories
# ===============================

@pytest.mark.parametrize(
    "factory_class",
    [
        EconomicPackageFactory,
        NormalPackageFactory,
        ProPackageFactory,
        LuxuryPackageFactory,
        BasicBreakfastPackageFactory,
        DeluxeBreakfastPackageFactory,
    ],
)
def test_add_meal_package_factories(factory_class):

    price_processor = PriceProcessor(WithoutTax())
    factory = factory_class(price_processor)

    builder = OrderBuilder()
    builder.add(factory)

    order = builder.build()

    assert len(order.items) >= 2

    assert order.total_price > 0


# ===============================
#   Builder without payment
# ===============================

def test_builder_creates_order_without_payment():

    builder = OrderBuilder()

    builder.add(PizzaFactory("margherita", 80))
    builder.add(CoffeeFactory("americano", 30))

    order = builder.build()

    assert len(order.items) == 2
    assert {item.name for item in order.items} == {"margherita", "americano"}
    assert order.total_price == 110


# ===============================
#   Invalid object handling
# ===============================

def test_invalid_object_raises_value_error():
    builder = OrderBuilder()

    with pytest.raises(ValueError):
        builder.add(123)


# ===============================
#   Builder reset after build()
# ===============================

def test_builder_reset_after_build():
    builder = OrderBuilder()

    builder.add(PizzaFactory("pepperoni", 100))
    first_order = builder.build()

    second_order = builder.build()

    assert len(first_order.items) == 1
    assert first_order.total_price == 100

    assert len(second_order.items) == 0
    assert second_order.total_price == 0
