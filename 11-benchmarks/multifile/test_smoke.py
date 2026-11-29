import unittest
from telemetry.decoder import decode
from telemetry.pipeline import summarize
from telemetry.export import rows
from telemetry.units import convert
from telemetry.calibration import Calibration


class SmokeTests(unittest.TestCase):
    def test_decoder(self):
        self.assertEqual(decode("1,A,20").raw, 20)
        self.assertIsNone(decode("invalid"))

    def test_pipeline(self):
        self.assertEqual(summarize(["1,A,20", "2,A,30", "3,B,10"]),
                         {"A": (2, 25), "B": (1, 10)})

    def test_export(self):
        self.assertEqual(rows(["1,A,20", "invalid"], "F"), [(1, "A", 68)])

    def test_defaults(self):
        self.assertEqual(convert(0, "F"), 32)
        self.assertEqual(Calibration().gain, 1)
