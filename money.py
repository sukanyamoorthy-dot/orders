"""Decimal money helpers.

All monetary amounts in orders/ are represented as decimal.Decimal and
rounded to cents with ROUND_HALF_UP (so an exact half cent rounds away from
zero: 10.825 -> 10.83).
"""
from decimal import Decimal, ROUND_HALF_UP

CENTS = Decimal("0.01")
ROUNDING = ROUND_HALF_UP


def to_decimal(value):
    """Convert an int, float, str or Decimal to Decimal without float noise.

    Floats go through str() so 0.1 becomes Decimal('0.1'), not
    Decimal('0.1000000000000000055511151231257827...').
    """
    if isinstance(value, Decimal):
        return value
    if isinstance(value, bool):
        raise TypeError("bool is not a money amount: %r" % (value,))
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, (int, str)):
        return Decimal(value)
    raise TypeError("cannot convert %s to Decimal: %r" % (type(value).__name__, value))


def quantize(value):
    """Round `value` to cents (2 places) using ROUND_HALF_UP; returns Decimal."""
    return to_decimal(value).quantize(CENTS, rounding=ROUNDING)
