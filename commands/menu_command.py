from typing import List

from commands.base_command import Command


class MenuCommand(Command):

    name = "menu"

    def execute(self, args: List[str]) -> None:

        print("---- MENU ----")

        print("\nFoods:")
        print("Pizza")
        print("Burger")
        print("Soup")

        print("\nDrinks:")
        print("Coffee")
        print("Tea")
        print("Juice")

        print("\nDesserts:")
        print("Cake")
        print("Jelly")
