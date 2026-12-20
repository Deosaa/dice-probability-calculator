import itertools
import operator
import unittest
from collections import Counter
from fractions import Fraction
from unittest.mock import patch
from dice import SIDES, distribution, expected_value, target_probability, parse_notation, roll
from app import calculate
from tests.test_m3 import GuiTests as BaseGui

class NumericalAudit(unittest.TestCase):
    def test_independent_enumeration(self):
        for sides in SIDES:
            for count in (1,2,3) if sides <= 20 else (1,2):
                for modifier in (-5,0,7):
                    with self.subTest(sides=sides,count=count,modifier=modifier):
                        oracle=Counter(sum(x)+modifier for x in itertools.product(range(1,sides+1),repeat=count))
                        self.assertEqual(distribution(count,sides,modifier),oracle)
                        for symbol,op in [('>=',operator.ge),('>',operator.gt),('<=',operator.le),('<',operator.lt),('==',operator.eq),('!=',operator.ne)]:
                            for target in (min(oracle)-1,min(oracle),int(expected_value(count,sides,modifier)),max(oracle),max(oracle)+1):
                                self.assertEqual(target_probability(count,sides,target,modifier,symbol),Fraction(sum(v for k,v in oracle.items() if op(k,target)),sides**count))
    def test_all_supported_maximum_pools(self):
        for sides in SIDES:
            d=distribution(100,sides,-17)
            self.assertEqual(sum(d.values()),sides**100)
            self.assertEqual((min(d),max(d)),(83,100*sides-17))
            self.assertEqual(list(d.values()),list(reversed(d.values())))
            self.assertEqual(Fraction(sum(k*v for k,v in d.items()),sum(d.values())),expected_value(100,sides,-17))
    def test_invalid_targets(self):
        for value in (True,False,2.5,2.0,None,[],float('inf'),float('nan'),'2.5',''):
            with self.subTest(value=value), self.assertRaises(ValueError): calculate('d6',value,'>=')
    def test_notation_limits(self):
        for value in ('0d6','101d6','d7','2d6+','d6+d8',' '*101,None):
            with self.assertRaises(ValueError): parse_notation(value)
        self.assertEqual(parse_notation('  D 6 - 2 '),(1,6,-2))
    def test_roll_extremes(self):
        for face in (1,100):
            with patch('dice.randint',return_value=face): self.assertEqual(roll(100,100,-5),100*face-5)
    def test_large_modifier(self):
        m=10**80
        self.assertEqual(calculate('d6+'+str(m),str(m+4),'>=')[2],Fraction(1,2))

class GuiAudit(BaseGui):
    def test_resize_and_repeated_refresh(self):
        for size in ('480x420','1000x700','760x560'):
            self.root.geometry(size); self.root.update()
            self.app.refresh(); self.root.update()
            self.assertTrue(self.app.canvas.find_all())
    def test_invalid_target_recovery(self):
        self.app.target.set('bad'); self.app.refresh()
        self.assertFalse(self.app.outcomes); self.assertFalse(self.app.canvas.find_all())
        self.app.target.set('7'); self.app.refresh()
        self.assertFalse(self.app.error.get()); self.assertTrue(self.app.canvas.find_all())
    def test_invalid_roll_recovery(self):
        self.app.notation.set('bad'); self.app.do_roll(); self.assertTrue(self.app.error.get())
        self.app.notation.set('d6'); self.app.do_roll(); self.assertFalse(self.app.error.get())

# Avoid discovering the imported base class twice.
del BaseGui
