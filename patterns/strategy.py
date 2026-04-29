from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class PaymentStrategyResult:
    """
    Represents the result of executing a payment strategy.

    Attributes:
        amount (float): The total amount being paid.
        fee (float): The processing fee applied based on the selected strategy.
    """
    amount: float
    fee: float


class PaymentStrategy(ABC):
    """
    Abstract Strategy for handling payment operations.

    Concrete implementations must override the `pay` method to define
    different behaviors (online payment, cash, wallet, etc.).
    """

    @abstractmethod
    def pay(self, amount: float) -> PaymentStrategyResult:
        """
        Process the payment and return the resulting amount and fee.

        Args:
            amount (float): The amount to be paid.

        Returns:
            PaymentStrategyResult: The processed amount and fee.
        """
        raise NotImplementedError


class OnlinePayment(PaymentStrategy):
    """
    Online payment strategy using card information.

    Processes the payment through an online payment gateway and applies
    a 2% transaction fee.
    """

    def __init__(self, card_number: str, cvv: str):
        """
        Initialize the strategy with card details.

        Args:
            card_number (str): User's card number.
            cvv (str): Card CVV code.
        """
        self.card_number = card_number
        self.cvv = cvv

    def pay(self, amount: float) -> PaymentStrategyResult:
        """
        Execute an online payment.

        Args:
            amount (float): The amount to be paid.

        Returns:
            PaymentStrategyResult: Payment result with a 2% online fee.
        """
        print(f'Processing online payment of ${amount:.2f} for {self.card_number}')
        return PaymentStrategyResult(amount, amount * 0.02)


class CashPayment(PaymentStrategy):
    """
    Cash payment strategy.

    Applies a minimal processing fee of 1%.
    """

    def pay(self, amount: float) -> PaymentStrategyResult:
        """
        Execute a cash payment.

        Args:
            amount (float): Amount to be paid.

        Returns:
            PaymentStrategyResult: Result with 1% cash processing fee.
        """
        print(f'Processing cash payment of ${amount:.2f}')
        return PaymentStrategyResult(amount, amount * 0.01)


class WalletPayment(PaymentStrategy):
    """
    Wallet payment strategy using the user's website account balance.

    Applies a 1% transaction fee.
    """

    def pay(self, amount: float) -> PaymentStrategyResult:
        """
        Execute a wallet balance payment.

        Args:
            amount (float): Amount to be paid.

        Returns:
            PaymentStrategyResult: Result with a 1% wallet fee.
        """
        print(f'Processing in website wallet payment of ${amount:.2f}')
        return PaymentStrategyResult(amount, amount * 0.01)


class PaymentProcessor:
    """
    Context class for executing payment using a selected PaymentStrategy.

    Allows dynamically changing strategies at runtime.
    """

    def __init__(self, strategy: PaymentStrategy = None):
        """
        Initialize the processor with an optional strategy.

        Args:
            strategy (PaymentStrategy, optional): Initial strategy.
        """
        self._strategy = strategy

    @property
    def strategy(self):
        """Get the current payment strategy."""
        return self._strategy

    @strategy.setter
    def strategy(self, value: PaymentStrategy):
        """Set a new payment strategy."""
        self._strategy = value

    def process_payment(self, amount: float) -> PaymentStrategyResult:
        """
        Execute the payment using the active strategy.

        Args:
            amount (float): The payment amount.

        Returns:
            PaymentStrategyResult: The result of strategy execution.

        Raises:
            ValueError: If no strategy has been set.
        """
        if self.strategy is None:
            raise ValueError('Strategy is not set')

        return self.strategy.pay(amount)


# ===============================
# Price Strategy Section
# ===============================

class PriceStrategy(ABC):
    """
    Abstract Strategy for calculating price adjustments.

    Concrete strategies define different pricing behaviors:
    - No tax
    - Taxed
    - Discounted pricing
    """

    @abstractmethod
    def price(self, amount: float) -> float:
        """
        Adjust the base amount according to the pricing rule.

        Args:
            amount (float): Original amount.

        Returns:
            float: Adjusted price.
        """
        raise NotImplementedError


class WithoutTax(PriceStrategy):
    """
    Pricing strategy that leaves the amount unchanged.
    """

    def price(self, amount: float) -> float:
        """Return the amount unchanged."""
        return amount


class WithTax(PriceStrategy):
    """
    Pricing strategy that applies a 20% tax to the amount.
    """

    def price(self, amount: float) -> float:
        """Return the amount with 20% tax applied."""
        return amount * 1.2


class Discounted(PriceStrategy):
    """
    Pricing strategy that applies a percentage discount.

    Args:
        percent (float): Discount percentage (0–100).
    """

    def __init__(self, percent: float):
        self._percent = percent

    def price(self, amount: float) -> float:
        """
        Apply the discount.

        Args:
            amount (float): Original price.

        Returns:
            float: Discounted price.
        """
        return amount * (1 - self._percent / 100)


class PriceProcessor:
    """
    Context class for executing pricing strategies.

    Determines the final price based on the active PriceStrategy.
    """

    def __init__(self, strategy: PriceStrategy = None):
        """
        Initialize the processor with an optional strategy.

        Args:
            strategy (PriceStrategy, optional): Initial pricing strategy.
        """
        self.__strategy = strategy

    @property
    def strategy(self):
        """Get the current pricing strategy."""
        return self.__strategy

    @strategy.setter
    def strategy(self, value: PriceStrategy):
        """Set a new pricing strategy."""
        self.__strategy = value

    def process_pricing(self, amount: float) -> float:
        """
        Apply the current pricing strategy to the given amount.

        Args:
            amount (float): The base amount.

        Returns:
            float: The adjusted price.

        Raises:
            ValueError: If no strategy has been set.
        """
        if self.strategy is None:
            raise ValueError('Strategy is not set')
        return self.strategy.price(amount)
