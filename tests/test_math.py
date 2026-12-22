import unittest
from calculator.evaluator import evaluate
from calculator.operations.memory import Memory


class Expressions(unittest.TestCase):
    def test_add(self):
        self.assertAlmostEqual(evaluate("2+3"), 5)

    def test_subtract(self):
        self.assertAlmostEqual(evaluate("1-3"), -2)

    def test_multiply(self):
        self.assertAlmostEqual(evaluate("3×4"), 12)

    def test_divide(self):
        self.assertAlmostEqual(evaluate("7÷2"), 3.5)

    def test_modulo(self):
        self.assertAlmostEqual(evaluate("17%5"), 2)

    def test_power(self):
        self.assertAlmostEqual(evaluate("2^3^2"), 512)

    def test_negative_exponent(self):
        self.assertAlmostEqual(evaluate("2^-3"), 0.125)

    def test_unary(self):
        self.assertAlmostEqual(evaluate("-2^2"), -4)

    def test_sine(self):
        self.assertAlmostEqual(evaluate("sin(30)"), 0.5)

    def test_cosine(self):
        self.assertAlmostEqual(evaluate("cos(180)"), -1)

    def test_root(self):
        self.assertAlmostEqual(evaluate("sqrt(81)"), 9)

    def test_floor(self):
        self.assertAlmostEqual(evaluate("floor(-2.1)"), -3)

    def test_ceil(self):
        self.assertAlmostEqual(evaluate("ceil(-2.1)"), -2)

    def test_comma(self):
        self.assertAlmostEqual(evaluate("1,25 + .75"), 2)

    def test_priority(self):
        self.assertAlmostEqual(evaluate("2+3*4"), 14)

    def test_parentheses(self):
        self.assertAlmostEqual(evaluate("(2+3)*4"), 20)

    def test_precision(self):
        self.assertAlmostEqual(evaluate("0.1+0.2"), 0.3)

    def test_scientific(self):
        self.assertAlmostEqual(evaluate("1e-5*100000"), 1)

    def test_division_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("5/0")

    def test_mod_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1%0")

    def test_root_negative(self):
        with self.assertRaises(ValueError):
            evaluate("sqrt(-1)")

    def test_complex(self):
        with self.assertRaises(ValueError):
            evaluate("(-4)^0.5")

    def test_unknown(self):
        with self.assertRaises(ValueError):
            evaluate("abc(3)")

    def test_empty(self):
        with self.assertRaises(ValueError):
            evaluate("")

    def test_unfinished(self):
        with self.assertRaises(ValueError):
            evaluate("1+")

    def test_missing_bracket(self):
        with self.assertRaises(ValueError):
            evaluate("(3+2")

    def test_extra(self):
        with self.assertRaises(ValueError):
            evaluate("1 2")

    def test_symbol(self):
        with self.assertRaises(ValueError):
            evaluate("3@")


class Registers(unittest.TestCase):
    def test_isolation(self):
        first, second = Memory(), Memory()
        first.change(7)
        self.assertEqual(second.value, 0)
        self.assertEqual(first.value, 7)
