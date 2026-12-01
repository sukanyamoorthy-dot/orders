from orders import pricing, inventory, store, report

_store = store.OrderStore()

def place(items, discount=0):
    inventory.reserve(items)
    total = pricing.order_total(items, discount)
    # order_total already returns a Decimal rounded to cents.
    return _store.add_order({"items": items, "total": total})

if __name__ == "__main__":
    place([{"sku": "widget", "price": 9.99, "qty": 2}], discount=10)
    print(report.summary(_store._db))
