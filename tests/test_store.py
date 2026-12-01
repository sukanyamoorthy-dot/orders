import unittest
from orders import store


class TestListOrders(unittest.TestCase):
    def test_page1_returns_first_item(self):
        # 3 orders, page=1, per_page=3 → should return all 3 starting at index 0
        db = [{"id": 1}, {"id": 2}, {"id": 3}]
        result = store.list_orders(db, page=1, per_page=3)
        self.assertEqual(result, [{"id": 1}, {"id": 2}, {"id": 3}])


class TestAddOrder(unittest.TestCase):
    def setUp(self):
        store._DB.clear()

    def test_first_order_id_is_1_on_fresh_store(self):
        result = store.add_order({"sku": "widget"})
        self.assertEqual(result["id"], 1)

    def test_add_order_does_not_mutate_input(self):
        order = {"sku": "widget"}
        store.add_order(order)
        self.assertNotIn("id", order)


class TestListOrdersPageZero(unittest.TestCase):
    def test_page_zero_raises_value_error(self):
        db = [{"id": 1}, {"id": 2}]
        with self.assertRaises(ValueError):
            store.list_orders(db, page=0)


if __name__ == "__main__":
    unittest.main()
