import pytest

from patterns.factory_method import (
    PizzaFactory, BurgerFactory, SoupFactory, SaladFactory,
    OmeletFactory, FriedEggsFactory,
    WaterFactory, CoffeeFactory, TeaFactory, JuiceFactory,
    CakeFactory, JellyFactory
)


# =============================
# Food Factory Tests
# =============================

@pytest.mark.parametrize("factory_cls,name", [
    (PizzaFactory, "pepperoni"),
    (BurgerFactory, "cheese"),
    (SoupFactory, "mushroom"),
    (SaladFactory, "caesar"),
    (OmeletFactory, "classic"),
    (FriedEggsFactory, "double"),
])
def test_food_factories(factory_cls, name, capsys):
    factory = factory_cls(name, 10.0)

    food = factory.cook()

    captured = capsys.readouterr()

    assert food.name == name
    assert food.price == 10.0
    assert "prepared" in captured.out.lower()


# =============================
# Drink Factory Tests
# =============================

@pytest.mark.parametrize("factory_cls,name", [
    (WaterFactory, "mineral"),
    (CoffeeFactory, "espresso"),
    (TeaFactory, "green"),
    (JuiceFactory, "orange"),
])
def test_drink_factories(factory_cls, name, capsys):
    factory = factory_cls(name, 5.0)

    drink = factory.serve()

    captured = capsys.readouterr()

    assert drink.name == name
    assert drink.price == 5.0
    assert "prepared" in captured.out.lower()


# =============================
# Dessert Factory Tests
# =============================

@pytest.mark.parametrize("factory_cls,name", [
    (CakeFactory, "chocolate"),
    (JellyFactory, "strawberry"),
])
def test_dessert_factories(factory_cls, name, capsys):
    factory = factory_cls(name, 7.5)

    dessert = factory.serve()

    captured = capsys.readouterr()

    assert dessert.name == name
    assert dessert.price == 7.5
    assert "prepared" in captured.out.lower()


# =============================
# Direct create_* methods
# =============================

def test_create_methods_directly():
    pizza = PizzaFactory("pepperoni", 12).create_food()
    coffee = CoffeeFactory("latte", 4).create_drink()
    cake = CakeFactory("vanilla", 8).create_dessert()

    assert pizza.name == "pepperoni"
    assert coffee.name == "latte"
    assert cake.name == "vanilla"

    assert pizza.price == 12
    assert coffee.price == 4
    assert cake.price == 8
