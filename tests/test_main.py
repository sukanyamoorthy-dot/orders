import unittest
from decimal import Decimal
from unittest import mock

from orders import inventory, main, store


class TestPlace(unittest.TestCase):
    def setUp(self):
        # Isolate from module-level state: restore STOCK and use a fresh store.
        patcher = mock.patch.dict(inventory.STOCK, {"widget": 10})
        patcher.start()
        self.addCleanup(patcher.stop)
        store_patcher = mock.patch.object(main, "_store", store.OrderStore())
        store_patcher.start()
        self.addCleanup(store_patcher.stop)

    def test_stored_total_is_decimal_cents(self):
        # 9.99 * 2 * 0.90 * 1.0825 = 19.465515 -> 19.47 (same as the float code)
        order = main.place([{"sku": "widget", "price": 9.99, "qty": 2}], discount=10)
        self.assertEqual(order["total"], Decimal("19.47"))
        self.assertEqual(str(order["total"]), "19.47")


if __name__ == "__main__":
    unittest.main()
