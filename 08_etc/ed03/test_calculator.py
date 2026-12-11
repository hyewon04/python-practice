# test_calculator.py

import unittest
from p01_unittest_run import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        print("-----setUp-----")
        self.calc = Calculator()

    def test_add(self):
        print("*****test_add*****")
        result = self.calc.add(10,20)
        self.assertEqual(result,30)

    def test_subtract(self):
        print("*****test_subtract*****")
        result = self.calc.subtract(20,10)
        self.assertEqual(result,10)

if __name__ == "__main__":
    unittest.main()