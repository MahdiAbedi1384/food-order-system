from dataclasses import dataclass, field

from patterns.builder import FactoryType

@dataclass
class MenuItem:
    """
    Represents a single item in the menu.

    A MenuItem wraps a product created by a factory and extracts
    its name and price for use in orders and meal packages.
    """

    item: FactoryType
    name: str = field(init=False)
    price: float = field(init=False)

    def __post_init__(self):
        """
        Extract name and price from the provided factory product.
        """
        self.name = self.item.name
        self.price = self.item.price

    def get_name(self) -> str:
        return self.name

    def get_price(self) -> float:
        return self.price
