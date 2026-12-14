# ==========================================
# PYTHON CALCULATOR - AUTOMATED TESTS
# ==========================================

import unittest

# Import the calculate function from our application
from calculator import calculate

class TestCalculator(unittest.TestCase):

    # Test addition
    def test_addition(self):
        result = calculate(10, "+", 5)
        self.assertEqual(result, 15)

    # Test subtraction
    def test_subtraction(self):
        result = calculate(20, "-", 8)
        self.assertEqual(result, 12)

    # Test multiplication
    def test_multiplication(self):
        result = calculate(6, "*", 7)
        self.assertEqual(result, 42)

    # Test division
    def test_division(self):
        result = calculate(100, "/", 4)
        self.assertEqual(result, 25)

    # Test division by zero
    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "/", 0)

    # Test invalid operator
    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(10, "%", 5)

    # Test negative numbers
    def test_negative_numbers(self):
        result = calculate(-10, "+", 5)
        self.assertEqual(result, -5)

# Run the tests
if __name__ == "__main__":
    unittest.main()