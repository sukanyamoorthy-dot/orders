import unittest
from decimal import Decimal
from orders import money


class TestToDecimal(unittest.TestCase):
    def test_decimal_passes_through(self):
        d = Decimal("1.23")
        self.assertIs(money.to_decimal(d), d)

    def test_int(self):
        self.assertEqual(money.to_decimal(5), Decimal("5"))

    def test_float_has_no_binary_noise(self):
        self.assertEqual(money.to_decimal(0.1), Decimal("0.1"))
        self.assertEqual(money.to_decimal(19.99), Decimal("19.99"))

    def test_str(self):
        self.assertEqual(money.to_decimal("10.825"), Decimal("10.825"))

    def test_rejects_bool_and_none(self):
        with self.assertRaises(TypeError):
            money.to_decimal(True)
        with self.assertRaises(TypeError):
            money.to_decimal(None)


class TestQuantize(unittest.TestCase):
    def test_returns_two_places(self):
        self.assertEqual(str(money.quantize(10)), "10.00")

    def test_half_cent_rounds_up(self):
        self.assertEqual(money.quantize("10.825"), Decimal("10.83"))
        self.assertEqual(money.quantize("97.425"), Decimal("97.43"))

    def test_float_half_cent_rounds_up(self):
        # float round(10.825, 2) gives 10.82; going via str() avoids that.
        self.assertEqual(money.quantize(10.825), Decimal("10.83"))

    def test_below_half_rounds_down(self):
        self.assertEqual(money.quantize("50.9745"), Decimal("50.97"))

    def test_negative_half_rounds_away_from_zero(self):
        self.assertEqual(money.quantize("-0.005"), Decimal("-0.01"))


if __name__ == "__main__":
    unittest.main()
