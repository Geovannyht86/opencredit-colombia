import unittest
from decimal import Decimal
from opencredit import simulate, affordability

class CreditTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(simulate("1200000","0",12)["payment"], Decimal("100000.00"))
    def test_fees(self):
        x=simulate("1200000","0",12,"10000","5000")
        self.assertEqual(x["net"],Decimal("1190000.00"))
        self.assertEqual(x["cost"],Decimal("70000.00"))
    def test_interest(self):
        self.assertGreater(simulate("1000000","20",12)["cost"],0)
    def test_invalid(self):
        for args in [("0","0",12),("100","0",0),("100","0",True),("100","0",12,"100"),("1e6","0",12)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                simulate(*args)
    def test_deficit(self):
        self.assertTrue(affordability("1000000","800000","100000","200000")["deficit"])
    def test_no_margin(self):
        self.assertEqual(affordability("100","50","25","25")["warning"],"No hay margen suficiente")

if __name__ == "__main__":
    unittest.main()
