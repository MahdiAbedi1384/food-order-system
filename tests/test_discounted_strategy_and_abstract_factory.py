import pytest
from patterns.strategy import PriceProcessor, Discounted, WithTax, WithoutTax
from patterns.abstract_factory import (
    EconomicPackageFactory,
    NormalPackageFactory,
    ProPackageFactory,
    LuxuryPackageFactory,
)
from patterns.strategy import PaymentProcessor, OnlinePayment, CashPayment, WalletPayment


# ===================================================
# 1. PriceStrategy Tests (Discounted + other combos)
# ===================================================

@pytest.mark.parametrize("amount,percent,expected", [
    (100, 10, 90),
    (200, 25, 150),
    (50, 0, 50),
    (99.99, 50, pytest.approx(49.995, rel=1e-3)),
])
def test_discounted_price_strategy(amount, percent, expected):
    strategy = Discounted(percent)
    result = strategy.price(amount)
    assert result == expected


def test_price_processor_with_discounted_strategy():
    processor = PriceProcessor(Discounted(20))
    assert processor.process_pricing(100) == 80


def test_price_processor_with_all_strategies():
    base = 100
    assert PriceProcessor(WithoutTax()).process_pricing(base) == 100
    assert PriceProcessor(WithTax()).process_pricing(base) == 120
    assert PriceProcessor(Discounted(10)).process_pricing(base) == 90


def test_price_processor_raises_if_no_strategy():
    processor = PriceProcessor()
    with pytest.raises(ValueError):
        processor.process_pricing(100)


# ===================================================
# 2. Abstract Factory Integration With Discounted
# ===================================================

@pytest.mark.parametrize("factory_class", [
    EconomicPackageFactory,
    NormalPackageFactory,
    ProPackageFactory,
    LuxuryPackageFactory
])
def test_abstract_factory_with_discount(factory_class):
    """Ensure the package price correctly applies the discount strategy."""
    discounted_processor = PriceProcessor(Discounted(10))
    factory = factory_class(discounted_processor)

    package = factory.create_package()
    base_price = (
        (factory.get_food_factory().price if factory.get_food_factory() else 0)
        + (factory.get_drink_factory().price if factory.get_drink_factory() else 0)
        + (factory.get_dessert_factory().price if factory.get_dessert_factory() else 0)
    )
    expected_discounted_price = base_price * 0.9

    assert "total_price" in package
    assert package["total_price"] == pytest.approx(expected_discounted_price, rel=1e-3)


# ===================================================
# 3. Payment Strategies Integration
# ===================================================

@pytest.mark.parametrize("strategy_cls,expected_fee_rate", [
    (OnlinePayment, 0.02),
    (CashPayment, 0.01),
    (WalletPayment, 0.01),
])
def test_payment_strategies(strategy_cls, expected_fee_rate):
    processor = PaymentProcessor(strategy_cls("1111", "333") if strategy_cls is OnlinePayment else strategy_cls())
    amount = 100.0
    result = processor.process_payment(amount)

    assert abs(result.fee - amount * expected_fee_rate) < 1e-6
    assert result.amount == amount


def test_payment_processor_raises_without_strategy():
    processor = PaymentProcessor()
    with pytest.raises(ValueError):
        processor.process_payment(50)
