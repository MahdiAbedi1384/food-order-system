from typing import List

from commands.base_command import Command
from patterns.builder import OrderBuilder
from patterns.factory_method import PizzaFactory, CoffeeFactory, CakeFactory
from patterns.abstract_factory import EconomicPackageFactory
from patterns.strategy import PriceProcessor, WithoutTax


class DemoCommand(Command):

    name = "demo"

    def execute(self, args: List[str]) -> None:

        print("\n==== FOOD ORDER SYSTEM DEMO ====\n")

        print("Menu:")
        print("Food: Pizza, Burger")
        print("Drinks: Coffee, Tea")
        print("Desserts: Cake, Jelly")

        print("\nCreating order...\n")

        builder = OrderBuilder()

        print("Adding Pizza...")
        builder.add(PizzaFactory("pepperoni", 120))

        print("Adding Coffee...")
        builder.add(CoffeeFactory("latte", 40))

        print("Adding Cake...")
        builder.add(CakeFactory("chocolate", 60))

        print("\nAdding Economic Package...")

        price_processor = PriceProcessor(WithoutTax())
        package_factory = EconomicPackageFactory(price_processor)

        builder.add(package_factory)

        order = builder.build()

        print("\n----- ORDER ITEMS -----\n")

        for item in order.items:
            print(f"{item.name} - {item.price}")

        print("\nTotal price:", order.total_price)

        print("\n==== DEMO FINISHED ====")
