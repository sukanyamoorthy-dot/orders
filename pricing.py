# Legacy pricing module -- no tests, no docs. Handle with care.
TAX = 0.0825

def apply_discount(total, percent):
    # percent is given as 10 for 10%
    return total - total * percent / 100

def line_total(price, qty, discount=0):
    return apply_discount(price * qty, discount)

def order_total(items, discount=0, tax=TAX):
    subtotal = 0
    for it in items:
        subtotal += line_total(it["price"], it["qty"], it.get("discount", 0))
    subtotal = apply_discount(subtotal, discount)
    return subtotal + subtotal * tax
