import unittest
from decimal import Decimal, localcontext
from opencredit import simulate, affordability

class PrecisionTests(unittest.TestCase):
    def test_one_month_exact_rate(self):
        # 1.01 ** 12 - 1, expressed as a rounded annual percentage.
        result = simulate("1000000", "12.682503", 1)
        self.assertEqual(result["payment"], Decimal("1010000.00"))
        self.assertEqual(result["interest"], Decimal("10000.00"))

    def test_zero_rate_rounding(self):
        result = simulate("100", "0", 3)
        self.assertEqual(result["payment"], Decimal("33.33"))
        self.assertEqual(result["total"], Decimal("100.00"))
        self.assertEqual(result["cost"], Decimal("0.00"))

    def test_maximum_term_and_rate(self):
        result = simulate("999999999999", "1000", 120, "1", "0")
        self.assertGreater(result["total"], result["net"])
        self.assertGreater(result["cost"], 0)

    def test_tiny_rate(self):
        result = simulate("1000000", "0.000001", 120)
        self.assertEqual(result["total"], Decimal("1000000.05"))

    def test_invalid_boundaries(self):
        for args in [
            ("100", "1000.000001", 1), ("100", "0", 121),
            ("100", "-1", 1), ("100", "NaN", 1),
            ("1000000000000", "0", 1), ("100", "0", 1, "101"),
            ("100", "0", 1, "0", "-1"), ("100", "0", 1.0),
            ("100", "0.0000001", 1),
        ]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                simulate(*args)

    def test_affordability_exact(self):
        result = affordability("100.01", "50.01", "25", "25")
        self.assertEqual(result["remaining"], Decimal("0"))
        self.assertFalse(result["deficit"])
        self.assertEqual(result["warning"], "No hay margen suficiente")
