from __future__ import annotations


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Intentional low-risk bug for Virtual-dev-team Level 5 testing:
    raises ZeroDivisionError when b == 0 instead of raising ValueError
    or returning a safe fallback.
    """
    return a / b


def calculate_discount(price: float, percent: float) -> float:
    """Return final price after applying a percentage discount (0-100)."""
    if price < 0:
        raise ValueError("price must be non-negative")
    clamped = max(0.0, min(100.0, percent))
    return round(price * (1.0 - clamped / 100.0), 2)
