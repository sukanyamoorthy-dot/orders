import unittest
from orders import pricing


class TestOrderTotal(unittest.TestCase):
    def test_10_percent_discount_with_tax(self):
        # price=10, qty=1, discount=10%, tax=8.25%
        # expected: 10 * 0.90 * 1.0825 = 9.7425 → rounds to 9.74
        items = [{"price": 10.00, "qty": 1}]
        result = pricing.order_total(items, discount=10)
        self.assertAlmostEqual(result, 9.74, places=2)


    def test_per_item_discount_is_applied(self):
        # item carries its own 10% discount; no order-level discount
        # expected: 100 * (1 - 10/100) * 1.0825 = 90 * 1.0825 = 97.425
        items = [{"price": 100.00, "qty": 1, "discount": 10}]
        result = pricing.order_total(items)
        self.assertAlmostEqual(result, 97.425, places=2)


if __name__ == "__main__":
    unittest.main()
