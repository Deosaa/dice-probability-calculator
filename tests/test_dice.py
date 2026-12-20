import unittest
from fractions import Fraction
from itertools import product
from collections import Counter
from dice import distribution, expected_value, roll, SIDES

class DiceTests(unittest.TestCase):
    def test_single_dice(self):
        for sides in SIDES:
            self.assertEqual(distribution(1,sides), dict.fromkeys(range(1,sides+1),1))
    def test_two_d6(self):
        self.assertEqual(distribution(2,6), dict(zip(range(2,13),[1,2,3,4,5,6,5,4,3,2,1])))
    def test_exhaustive(self):
        for count in range(1,5):
            for sides in (4,6,8):
                self.assertEqual(distribution(count,sides,-3),Counter(sum(p)-3 for p in product(range(1,sides+1),repeat=count)))
    def test_large(self):
        d=distribution(100,100)
        self.assertEqual(sum(d.values()),100**100)
        self.assertEqual((min(d),max(d)),(100,10000))
    def test_mean(self):
        self.assertEqual(expected_value(3,6,-2),Fraction(17,2))
    def test_invalid(self):
        for args in [(0,6),(101,6),(1,7),(True,6),(1,6,0.5),(1,6.0)]:
            with self.assertRaises(ValueError): distribution(*args)
    def test_roll_bounds(self):
        for _ in range(100):
            self.assertTrue(-1 <= roll(2,6,-3) <= 9)
