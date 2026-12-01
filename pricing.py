# Legacy pricing module -- handle with care. Covered by tests/test_pricing.py.
# All amounts are Decimal (see money.py); inputs may be int, float, str or Decimal.
from decimal import Decimal

from orders.money import to_decimal, quantize

TAX = Decimal("0.0825")  # default sales tax rate (8.25%)

def apply_discount(total, percent):
    """Return `total` reduced by `percent`.

    `percent` is on a 0-100 scale: pass 10 for 10% off, not 0.10.
    Returns an unrounded Decimal, e.g. apply_discount(200, 10) -> Decimal('180').
    """
    total = to_decimal(total)
    return total - total * to_decimal(percent) / 100

def line_total(price, qty, discount=0):
    """Return the cost of one line item: price * qty, minus the item's own
    discount (0-100 percent, see apply_discount). Tax is not applied here.
    Returns an unrounded Decimal.
    """
    return apply_discount(to_decimal(price) * to_decimal(qty), discount)

def order_total(items, discount=0, tax=TAX):
    """Return the final order amount, including tax.

    items:    list of dicts with "price" and "qty", plus an optional
              per-item "discount" (0-100 percent).
    discount: order-level discount (0-100 percent), applied to the subtotal
              after the per-item discounts.
    tax:      tax rate as a fraction (0.0825 = 8.25%), applied last.

    Returns a Decimal rounded to cents (ROUND_HALF_UP) -- only the final
    amount is rounded, never the intermediate steps.

    Order of operations: per-item discounts -> sum -> order discount -> tax.
    E.g. one item at 100.00 x 1 with a 10% item discount:
         100 * 0.90 = 90.00, then 90.00 * 1.0825 = 97.425 -> 97.43
    """
    subtotal = Decimal(0)
    for it in items:
        subtotal += line_total(it["price"], it["qty"], it.get("discount", 0))
    subtotal = apply_discount(subtotal, discount)
    return quantize(subtotal + subtotal * to_decimal(tax))
