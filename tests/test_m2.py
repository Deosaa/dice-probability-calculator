import unittest
from fractions import Fraction
from dice import parse_notation, target_probability, distribution

class NotationTests(unittest.TestCase):
    def test_valid(self):
        for text, expected in [('2d6+3',(2,6,3)),('D20',(1,20,0)),(' 3 D 8 - 2 ',(3,8,-2)),('100d100',(100,100,0)),('1d4+0',(1,4,0))]:
            with self.subTest(text=text): self.assertEqual(parse_notation(text),expected)
    def test_invalid(self):
        for text in ['', '0d6','101d6','2d7','2d6+','2d6+1d4','-2d6','2d6.5',None,'1 2d6','d6++2','d6'+'0'*100]:
            with self.subTest(text=text), self.assertRaises(ValueError): parse_notation(text)
    def test_integration(self):
        n,s,m=parse_notation('2d6+3')
        self.assertEqual(target_probability(n,s,10,m),Fraction(7,12))

class TargetTests(unittest.TestCase):
    def test_comparisons(self):
        for op, expected in [('>=',Fraction(7,12)),('>',Fraction(5,12)),('<=',Fraction(7,12)),('<',Fraction(5,12)),('==',Fraction(1,6)),('!=',Fraction(5,6))]:
            with self.subTest(op=op): self.assertEqual(target_probability(2,6,7,comparison=op),expected)
    def test_boundaries(self):
        self.assertEqual(target_probability(2,6,2),1)
        self.assertEqual(target_probability(2,6,13),0)
        self.assertEqual(target_probability(2,6,12),Fraction(1,36))
    def test_negative_modifier(self):
        self.assertEqual(target_probability(1,4,0,-3),Fraction(1,2))
    def test_invalid(self):
        for target, op in [(True,'>='),(1.5,'>='),(1,'='),(1,[])]:
            with self.assertRaises(ValueError): target_probability(1,6,target,comparison=op)
    def test_large_exact(self):
        self.assertEqual(target_probability(100,100,10000),Fraction(1,100**100))
    def test_complement(self):
        for t in range(-2,20):
            self.assertEqual(target_probability(3,6,t)+target_probability(3,6,t,comparison='<'),1)
