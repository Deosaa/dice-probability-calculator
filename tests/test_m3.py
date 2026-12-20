import unittest
from fractions import Fraction
from app import calculate, DiceApp
import tkinter as tk

class CalculationTests(unittest.TestCase):
    def test_calculation(self):
        outcomes, mean, p = calculate('2d6+3','10','>=')
        self.assertEqual((min(outcomes),max(outcomes),mean,p),(5,15,10,Fraction(7,12)))
    def test_invalid_target(self):
        with self.assertRaises(ValueError): calculate('d6','2.5','>=')
    def test_invalid_notation(self):
        with self.assertRaises(ValueError): calculate('bad','2','>=')

class GuiTests(unittest.TestCase):
    def setUp(self):
        try: self.root = tk.Tk()
        except tk.TclError as exc: self.skipTest(str(exc))
        self.addCleanup(self.root.destroy)
        self.app = DiceApp(self.root)
        self.root.update()
    def test_default_and_chart(self):
        self.assertIn('58.333333%',self.app.result.get())
        self.assertTrue(self.app.canvas.find_all())
    def test_invalid_and_recovery(self):
        self.app.notation.set('bad'); self.app.refresh()
        self.assertTrue(self.app.error.get()); self.assertFalse(self.app.outcomes)
        self.app.notation.set('d20'); self.app.target.set('20'); self.app.refresh()
        self.assertFalse(self.app.error.get()); self.assertIn('5.000000%',self.app.result.get())
    def test_roll(self):
        self.app.notation.set('d6+3'); self.app.do_roll()
        self.assertIn(int(self.app.roll_result.get().split()[-1]),range(4,10))
    def test_large_distribution(self):
        self.app.notation.set('100d100'); self.app.refresh(); self.root.update()
        self.assertEqual(len(self.app.outcomes),9901)
        self.assertLess(len(self.app.canvas.find_all()),90)
