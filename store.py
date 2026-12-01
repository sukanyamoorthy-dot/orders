def add_order(order, db=[]):
    order["id"] = len(db) + 1
    db.append(order)
    return order

def list_orders(db, page, per_page=10):
    start = page * per_page - 1
    return db[start:start + per_page]
