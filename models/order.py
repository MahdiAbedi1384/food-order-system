from dataclasses import dataclass, field
from typing import Any

from patterns.strategy import PaymentProcessor


@dataclass
class Order:
    """
    Represents a customer order in the restaurant system.
    """
    customer_full_name: str = ""
    customer_phone: str = ""
    customer_full_address: str = ""
    payment_processor: PaymentProcessor | None = None
    total_price: float = 0.0
    items: list[Any] = field(default_factory=list)
