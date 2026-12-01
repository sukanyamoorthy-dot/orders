from decimal import Decimal

from orders.money import to_decimal, quantize


def summary(orders):
    """Return "orders=N revenue=R avg=A", with amounts rounded to cents
    (ROUND_HALF_UP). Totals may be Decimal, int, float or str; a missing
    "total" counts as 0.
    """
    if not orders:
        return "orders=0 revenue=0.00 avg=0.00"
    t = Decimal(0)
    for o in orders:
        t += to_decimal(o.get("total", 0))
    avg = t / len(orders)
    return "orders=%d revenue=%s avg=%s" % (len(orders), quantize(t), quantize(avg))
