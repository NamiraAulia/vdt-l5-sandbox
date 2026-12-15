from __future__ import annotations


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Raises:
        ValueError: if ``a`` or ``b`` is missing (``None``) or not a number,
            or if ``b`` is zero. A clear ``ValueError`` is raised instead of
            letting a ``ZeroDivisionError`` leak to the caller.
    """
    if a is None or b is None:
        raise ValueError("a and b must be provided and must be numbers")
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("a and b must be numbers")
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b


def calculate_discount(price: float, percent: float) -> float:
    """Return final price after applying a percentage discount (0-100)."""
    if price < 0:
        raise ValueError("price must be non-negative")
    clamped = max(0.0, min(100.0, percent))
    return round(price * (1.0 - clamped / 100.0), 2)
