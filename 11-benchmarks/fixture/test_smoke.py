import unittest
from metrics import mean_valid
from filters import clamp
from conversion import convert_readings


class SmokeTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean_valid([2, None, 4]), 3)

    def test_clamp(self):
        self.assertEqual(clamp(10, 0, 5), 5)

    def test_conversion(self):
        self.assertEqual(convert_readings([0, None, 100], "F"), [32, None, 212])
