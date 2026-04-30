from typing import List

from commands.base_command import Command
from patterns.builder import OrderBuilder
from patterns.strategy import PriceProcessor, WithoutTax
from cli.menu_registry import FOODS, DRINKS, DESSERTS, PACKAGES


class InteractiveCLICommand(Command):
    """
    Interactive command-line interface for building orders.

    This command launches a REPL-style interface where users can
    browse the menu, add items or packages, and checkout an order.
    """

    name = "cli"

    def execute(self, args: List[str]) -> None:
        """
        Start the interactive ordering session.

        Args:
            args: Command-line arguments (not used in interactive mode).
        """

        builder = OrderBuilder()

        print("Food Order Interactive CLI")
        print("type help for commands\n")

        while True:

            command = input("> ").strip().lower()

            if command == "exit":
                print("bye!")
                break

            if command == "help":

                print("\ncommands:")
                print("menu")
                print("add <item>")
                print("add-package <name>")
                print("checkout")
                print("exit\n")

            elif command == "menu":

                print("\nFOODS:")
                for item in FOODS:
                    print("-", item)

                print("\nDRINKS:")
                for item in DRINKS:
                    print("-", item)

                print("\nDESSERTS:")
                for item in DESSERTS:
                    print("-", item)

                print("\nPACKAGES:")
                for item in PACKAGES:
                    print("-", item)

                print()

            elif command.startswith("add "):

                item = command.split(" ")[1]

                if item in FOODS:
                    builder.add(FOODS[item]())
                    print(item, "added")

                elif item in DRINKS:
                    builder.add(DRINKS[item]())
                    print(item, "added")

                elif item in DESSERTS:
                    builder.add(DESSERTS[item]())
                    print(item, "added")

                else:
                    print("item not found")

            elif command.startswith("add-package"):

                parts = command.split()

                if len(parts) < 2:
                    print("usage: add-package <name>")
                    continue

                name = parts[1]

                factory_class = PACKAGES.get(name)

                if not factory_class:
                    print("package not found")
                    continue

                processor = PriceProcessor(WithoutTax())
                factory = factory_class(processor)

                builder.add(factory)

                print(name, "package added")

            elif command == "checkout":

                order = builder.build()

                print("\n----- ORDER -----")

                for item in order.items:
                    print(item.name, "-", item.price)

                print("\nTotal:", order.total_price)
                print()

            else:
                print("unknown command")
