class OrderStore:
    def __init__(self):
        self._db = []

    def add_order(self, order):
        stored = {**order, "id": len(self._db) + 1}
        self._db.append(stored)
        return stored

    def list_orders(self, page, per_page=10):
        if page < 1:
            raise ValueError(f"page must be >= 1, got {page}")
        start = (page - 1) * per_page
        return self._db[start:start + per_page]
