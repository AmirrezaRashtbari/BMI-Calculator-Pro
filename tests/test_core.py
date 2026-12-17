import unittest
from bmi_calculator.core import calculate_bmi

class TestBMICalculation(unittest.TestCase):
    def test_normal_weight(self):
        result = calculate_bmi(70, 175)
        self.assertEqual(result.value, 22.9)
        self.assertEqual(result.category, "Normal weight")

    def test_underweight(self):
        self.assertEqual(calculate_bmi(45, 170).category, "Underweight")

    def test_overweight(self):
        self.assertEqual(calculate_bmi(85, 170).category, "Overweight")

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            calculate_bmi(0, 170)

    def test_invalid_height(self):
        with self.assertRaises(ValueError):
            calculate_bmi(70, 0)

if __name__ == "__main__":
    unittest.main()
