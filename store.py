_DB = []

def add_order(order, db=None):
    if db is None:
        db = _DB
    stored = {**order, "id": len(db) + 1}
    db.append(stored)
    return stored

def list_orders(db, page, per_page=10):
    if page < 1:
        raise ValueError(f"page must be >= 1, got {page}")
    start = (page - 1) * per_page
    return db[start:start + per_page]
