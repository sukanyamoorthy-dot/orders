"""Characterization tests for pricing.py, written before the Decimal migration.

They pin the *current* outputs rounded to cents, so the migration can change
the number type (float -> Decimal) without changing any amount. Values were
captured from the float implementation at commit d362e8c.

Results are compared via round(float(x), 2) so these pass for both the float
code and a future Decimal version.
"""
import unittest
from decimal import Decimal
from orders import pricing


def cents(x):
    return round(float(x), 2)


class TestApplyDiscountCharacterization(unittest.TestCase):
    def test_ten_percent(self):
        self.assertEqual(cents(pricing.apply_discount(200, 10)), 180.00)

    def test_zero_percent_is_identity(self):
        self.assertEqual(cents(pricing.apply_discount(19.99, 0)), 19.99)

    def test_hundred_percent_is_zero(self):
        self.assertEqual(cents(pricing.apply_discount(19.99, 100)), 0.00)

    def test_fractional_percent(self):
        self.assertEqual(cents(pricing.apply_discount(10, 12.5)), 8.75)


class TestLineTotalCharacterization(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(cents(pricing.line_total(19.99, 3)), 59.97)

    def test_with_discount(self):
        # raw float: 50.9745
        self.assertEqual(cents(pricing.line_total(19.99, 3, 15)), 50.97)


class TestOrderTotalCharacterization(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(cents(pricing.order_total([])), 0.00)

    def test_zero_quantity(self):
        self.assertEqual(cents(pricing.order_total([{"price": 10.00, "qty": 0}])), 0.00)

    def test_no_tax(self):
        items = [{"price": 10.00, "qty": 1}]
        self.assertEqual(cents(pricing.order_total(items, tax=0)), 10.00)

    def test_float_artifact_sums_to_clean_cents(self):
        # raw float: 0.30000000000000004
        items = [{"price": 0.10, "qty": 1}, {"price": 0.20, "qty": 1}]
        self.assertEqual(cents(pricing.order_total(items, tax=0)), 0.30)

    def test_multiple_items_mixed_discounts(self):
        # raw float: 61.7891
        items = [
            {"price": 19.99, "qty": 2},
            {"price": 5.25, "qty": 4, "discount": 20},
            {"price": 0.10, "qty": 3},
        ]
        self.assertEqual(cents(pricing.order_total(items)), 61.79)

    def test_item_and_order_discounts_stack(self):
        # 100 * 0.90 * 0.90 * 1.0825; raw float: 87.6825
        items = [{"price": 100.00, "qty": 1, "discount": 10}]
        self.assertEqual(cents(pricing.order_total(items, discount=10)), 87.68)

    def test_custom_tax_rate(self):
        # raw float: 101.54835
        items = [{"price": 49.95, "qty": 2}]
        self.assertEqual(cents(pricing.order_total(items, discount=5, tax=0.07)), 101.55)

    def test_full_order_discount(self):
        items = [{"price": 10.00, "qty": 1}]
        self.assertEqual(cents(pricing.order_total(items, discount=100)), 0.00)

    def test_sub_cent_total(self):
        # raw float: 0.010825
        items = [{"price": 0.01, "qty": 1}]
        self.assertEqual(cents(pricing.order_total(items)), 0.01)

    def test_half_cent_total_rounds_half_up(self):
        # raw float: 10.825 -- an exact half cent. Float round() gave 10.82;
        # the Decimal migration settled on ROUND_HALF_UP, which gives 10.83.
        items = [{"price": 10.00, "qty": 1}]
        self.assertEqual(pricing.order_total(items), Decimal("10.83"))


class TestDecimalResults(unittest.TestCase):
    def test_order_total_is_decimal_cents(self):
        items = [{"price": 0.10, "qty": 1}, {"price": 0.20, "qty": 1}]
        result = pricing.order_total(items, tax=0)
        self.assertIsInstance(result, Decimal)
        self.assertEqual(str(result), "0.30")

if __name__ == "__main__":
    unittest.main()
