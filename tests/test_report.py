import unittest
from decimal import Decimal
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

    def test_decimal_totals(self):
        orders = [{"total": Decimal("10.00")}, {"total": Decimal("20.01")}]
        self.assertEqual(report.summary(orders), "orders=2 revenue=30.01 avg=15.01")

    def test_avg_is_rounded_half_up(self):
        # 0.03 / 2 = 0.015 exactly -> 0.02 (float "%.2f" would give 0.01)
        orders = [{"total": Decimal("0.01")}, {"total": Decimal("0.02")}]
        self.assertEqual(report.summary(orders), "orders=2 revenue=0.03 avg=0.02")

    def test_float_totals_still_accepted(self):
        orders = [{"total": 0.10}, {"total": 0.20}]
        self.assertEqual(report.summary(orders), "orders=2 revenue=0.30 avg=0.15")
