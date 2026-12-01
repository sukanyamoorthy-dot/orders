import unittest
from orders import report


class TestSummary(unittest.TestCase):
    def test_empty_orders_does_not_crash(self):
        # CLAUDE.md says this crashes with ZeroDivisionError — verify the guard works
        result = report.summary([])
        self.assertEqual(result, "orders=0 revenue=0.00 avg=0.00")

    def test_order_missing_total_key_does_not_crash(self):
        # order dict without a "total" key should not raise KeyError
        result = report.summary([{"items": []}])
        self.assertEqual(result, "orders=1 revenue=0.00 avg=0.00")
