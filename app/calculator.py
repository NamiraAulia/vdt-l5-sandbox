from __future__ import annotations


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Raises:
        ValueError: if ``b`` is zero (division by zero is not allowed).
    """
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b


def calculate_discount(price: float, percent: float) -> float:
    """Return final price after applying a percentage discount (0-100)."""
    if price < 0:
        raise ValueError("price must be non-negative")
    clamped = max(0.0, min(100.0, percent))
    return round(price * (1.0 - clamped / 100.0), 2)
