import unittest
from decimal import Decimal
from calculator import estimate

class TestBudget(unittest.TestCase):
    def test_no_offer(self):
        self.assertEqual(estimate(20, 3)['first_year'], Decimal('720.00'))
    def test_partial_discount(self):
        r=estimate(20,3,25,3,10)
        self.assertEqual(r['estimated_savings'], Decimal('45.00'))
        self.assertEqual(r['first_year'], Decimal('685.00'))
        self.assertEqual(r['renewal_year_excluding_fees'], Decimal('720.00'))
    def test_full_discount(self):
        self.assertEqual(estimate(30,1,100,12)['first_year'], Decimal('0.00'))
    def test_zero_months(self):
        self.assertEqual(estimate(30,1,100,0)['first_year'], Decimal('360.00'))
    def test_invalid(self):
        for args in [(-1,), (20,0), (20,1,101), (20,1,0,13), ('NaN',)]:
            with self.assertRaises(ValueError): estimate(*args)

if __name__ == '__main__': unittest.main()
