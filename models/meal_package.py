from dataclasses import dataclass, field
from typing import List
from models.menu_item import MenuItem


@dataclass
class MealPackage:
    """
    Represents a bundle of menu items sold together as a package.
    """

    name: str
    items: List[MenuItem] = field(default_factory=list)

    def add_item(self, item: MenuItem) -> None:
        """َ
        Add a menu item to the package.
        Args:
            item: Menu item to add."""
        self.items.append(item)

    def total_price(self) -> float:
        """
        Calculate the total price of the package.
        """
        return sum(item.price for item in self.items)
