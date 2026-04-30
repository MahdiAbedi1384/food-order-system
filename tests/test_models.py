from models.menu_item import MenuItem
from models.meal_package import MealPackage


class DummyFactory:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# =========================
# MenuItem tests
# =========================

def test_menu_item_post_init_sets_fields():
    factory = DummyFactory("Pizza", 120)

    item = MenuItem(factory)

    assert item.name == "Pizza"
    assert item.price == 120


def test_menu_item_getters():
    factory = DummyFactory("Coffee", 40)

    item = MenuItem(factory)

    assert item.get_name() == "Coffee"
    assert item.get_price() == 40


# =========================
# MealPackage tests
# =========================

def test_meal_package_add_item():
    factory = DummyFactory("Burger", 100)
    item = MenuItem(factory)

    package = MealPackage("Lunch")

    package.add_item(item)

    assert len(package.items) == 1
    assert package.items[0].name == "Burger"


def test_meal_package_total_price():
    f1 = DummyFactory("Pizza", 120)
    f2 = DummyFactory("Juice", 30)

    item1 = MenuItem(f1)
    item2 = MenuItem(f2)

    package = MealPackage("Dinner")

    package.add_item(item1)
    package.add_item(item2)

    assert package.total_price() == 150


def test_meal_package_total_price_empty():
    package = MealPackage("Empty")

    assert package.total_price() == 0
