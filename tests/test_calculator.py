import unittest

from calculator import (
    add,
    divide,
    multiply,
    percentage,
    power,
    sqrt_value,
    subtract,
)


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(add(10, 5), 15)

    def test_subtraction(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_multiplication(self):
        self.assertEqual(multiply(5, 4), 20)

    def test_division(self):
        self.assertEqual(divide(20, 4), 5)

    def test_division_by_zero(self):
        with self.assertRaisesRegex(ValueError, "zero"):
            divide(10, 0)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_percentage(self):
        self.assertEqual(percentage(200, 15), 30)

    def test_square_root(self):
        self.assertEqual(sqrt_value(9), 3)

    def test_negative_square_root(self):
        with self.assertRaisesRegex(ValueError, "negative"):
            sqrt_value(-9)


if __name__ == "__main__":
    unittest.main()
