import unittest
from orders import store


class TestAddOrder(unittest.TestCase):
    def setUp(self):
        self.store = store.OrderStore()

    def test_first_order_id_is_1_on_fresh_store(self):
        result = self.store.add_order({"sku": "widget"})
        self.assertEqual(result["id"], 1)

    def test_add_order_does_not_mutate_input(self):
        order = {"sku": "widget"}
        self.store.add_order(order)
        self.assertNotIn("id", order)


class TestListOrders(unittest.TestCase):
    def setUp(self):
        self.store = store.OrderStore()

    def test_page1_returns_first_item(self):
        for i in range(1, 4):
            self.store._db.append({"id": i})
        result = self.store.list_orders(page=1, per_page=3)
        self.assertEqual(result, [{"id": 1}, {"id": 2}, {"id": 3}])

    def test_page_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.store.list_orders(page=0)


if __name__ == "__main__":
    unittest.main()
