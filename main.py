from orders import pricing, inventory, store, report

def place(items, discount=0):
    inventory.reserve(items)
    total = pricing.order_total(items, discount)
    return store.add_order({"items": items, "total": round(total, 2)})

if __name__ == "__main__":
    place([{"sku": "widget", "price": 9.99, "qty": 2}], discount=10)
    print(report.summary(store.add_order.__defaults__[0]))
