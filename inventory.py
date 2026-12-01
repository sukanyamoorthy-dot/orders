STOCK = {"widget": 10, "gadget": 5, "gizmo": 0}

def reserve(items, stock=STOCK):
    for it in items:
        if stock.get(it["sku"], 0) < it["qty"]:
            raise ValueError("out of stock: " + it["sku"])
    for it in items:
        stock[it["sku"]] -= it["qty"]
    return True
