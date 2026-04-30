from patterns.factory_method import (
    PizzaFactory,
    BurgerFactory,
    SoupFactory,
    SaladFactory,
    OmeletFactory,
    FriedEggsFactory,
    WaterFactory,
    CoffeeFactory,
    TeaFactory,
    JuiceFactory,
    CakeFactory,
    JellyFactory,
)

from patterns.abstract_factory import (
    EconomicPackageFactory,
    NormalPackageFactory,
    ProPackageFactory,
    LuxuryPackageFactory,
)


FOODS = {
    "pizza": lambda: PizzaFactory("pizza", 120),
    "burger": lambda: BurgerFactory("burger", 90),
    "soup": lambda: SoupFactory("soup", 70),
    "salad": lambda: SaladFactory("salad", 60),
    "omelet": lambda: OmeletFactory("omelet", 80),
    "fried-eggs": lambda: FriedEggsFactory("fried-eggs", 75),
}

DRINKS = {
    "water": lambda: WaterFactory("water", 10),
    "coffee": lambda: CoffeeFactory("coffee", 40),
    "tea": lambda: TeaFactory("tea", 25),
    "juice": lambda: JuiceFactory("juice", 35),
}

DESSERTS = {
    "cake": lambda: CakeFactory("cake", 60),
    "jelly": lambda: JellyFactory("jelly", 30),
}

PACKAGES = {
    "economic": EconomicPackageFactory,
    "normal": NormalPackageFactory,
    "pro": ProPackageFactory,
    "luxury": LuxuryPackageFactory,
}
