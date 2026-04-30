from typing import List

from commands.base_command import Command
from patterns.abstract_factory import (
    EconomicPackageFactory,
    NormalPackageFactory,
    ProPackageFactory,
    LuxuryPackageFactory,
)
from patterns.strategy import PriceProcessor, WithoutTax
from patterns.builder import OrderBuilder


class OrderPackageCommand(Command):

    name = "order-package"

    factories = {
        "economic": EconomicPackageFactory,
        "normal": NormalPackageFactory,
        "pro": ProPackageFactory,
        "luxury": LuxuryPackageFactory,
    }

    def execute(self, args: List[str]) -> None:

        if not args:
            print("Please provide package name")
            print("Available packages:", ", ".join(self.factories.keys()))
            return

        package_name = args[0].lower()

        factory_class = self.factories.get(package_name)

        if not factory_class:
            print("Invalid package")
            return

        price_processor = PriceProcessor(WithoutTax())

        factory = factory_class(price_processor)

        builder = OrderBuilder()
        builder.add(factory)

        order = builder.build()

        print(f"\nPackage: {package_name}\n")

        for item in order.items:
            print(f"{item.name} - {item.price}")

        print("\nTotal:", order.total_price)
