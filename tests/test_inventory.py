import unittest
from orders import inventory


class TestReserve(unittest.TestCase):
    def setUp(self):
        # Reset stock to known state before each test
        inventory.STOCK.update({"widget": 10, "gadget": 5, "gizmo": 0})

    def test_failed_reserve_does_not_decrement_earlier_items(self):
        # widget has stock, gizmo does not.
        # The whole reserve should fail atomically — widget stock must stay at 10.
        items = [
            {"sku": "widget", "qty": 1},  # passes check → decremented before gizmo check
            {"sku": "gizmo",  "qty": 1},  # stock=0 → raises ValueError
        ]
        with self.assertRaises(ValueError):
            inventory.reserve(items)
        # Bug: widget was already decremented to 9 before the ValueError was raised
        self.assertEqual(inventory.STOCK["widget"], 10)
