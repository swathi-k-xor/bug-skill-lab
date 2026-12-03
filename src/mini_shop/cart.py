"""Pricing helpers for a small online shop."""

from dataclasses import dataclass
from typing import Iterable


FREE_SHIPPING_THRESHOLD = 50.00
SHIPPING_FEE = 5.99


@dataclass(frozen=True)
class LineItem:
    unit_price: float
    quantity: int


def subtotal(items: Iterable[LineItem]) -> float:
    """Return the pre-discount total for all line items."""
    return round(sum(item.unit_price * item.quantity for item in items), 2)


def discount_amount(amount: float, percent: float) -> float:
    """Return the monetary value of a percentage discount."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return round(amount * percent / 100, 2)


def shipping_cost(amount: float) -> float:
    """Return the shipping charge for a pre-discount subtotal."""
    if amount >= FREE_SHIPPING_THRESHOLD:
        return 0.0
    return SHIPPING_FEE


def checkout_total(
    items: Iterable[LineItem],
    discount_percent: float = 0,
    tax_rate: float = 0,
) -> float:
    """Return the final amount due, including discount, shipping, and tax."""
    lines = list(items)
    amount = subtotal(lines)
    discounted_amount = amount - discount_amount(amount, discount_percent)
    before_tax = discounted_amount + shipping_cost(amount)
    return round(before_tax * (1 + tax_rate), 2)
