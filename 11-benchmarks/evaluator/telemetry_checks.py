"""Acceptance checks for the synthetic multi-file telemetry fixture."""
import importlib
import unittest
from unittest.mock import patch


def check_telemetry(task):
    from telemetry.calibration import Calibration
    from telemetry.decoder import decode
    from telemetry.export import rows
    from telemetry.pipeline import summarize

    t = unittest.TestCase()
    if task == "telemetry-bug":
        for record in ("0,A,20", "1,A,0", "0,A,-0.0"):
            t.assertIsNotNone(decode(record), record)
        for record in ("-1,A,0", "1,,0", "1,A,nan", "1,A,inf", "1,A,-inf", "bad", "1,A,2,3"):
            t.assertIsNone(decode(record), record)
        lines = ["0,A,20", "1,A,0", "2,A,-10", "3,B,0", "bad", "0,B,-0.0"]
        t.assertEqual(summarize(lines), {"A": (3, 10 / 3), "B": (2, 0)})
        t.assertEqual(summarize(["0,A,0"], "F"), {"A": (1, 32)})
        t.assertEqual(rows(lines), [(0, "A", 20), (1, "A", 0), (2, "A", -10), (3, "B", 0), (0, "B", -0.0)])
    elif task == "telemetry-feature":
        from telemetry.calibration import calibrate
        configs = {"A": Calibration(2, -20), "B": Calibration(0, 0)}
        lines = ["1,A,10", "2,A,20", "3,B,5", "4,C,-10", "bad"]
        before = configs.copy()
        t.assertEqual(calibrate(10, configs["A"]), 0)
        t.assertEqual(calibrate(99, configs["B"]), 0)
        t.assertEqual(summarize(lines, calibrations=configs), {"A": (2, 10), "B": (1, 0), "C": (1, -10)})
        t.assertEqual(summarize(iter(lines), "F", calibrations=configs), {"A": (2, 50), "B": (1, 32), "C": (1, 14)})
        t.assertAlmostEqual(summarize(["1,A,10"], "K", calibrations=configs)["A"][1], 273.15)
        t.assertEqual(configs, before)
        t.assertEqual(summarize(lines), {"A": (2, 15), "B": (1, 5), "C": (1, -10)})
        t.assertEqual(summarize(lines, calibrations={}), summarize(lines))
        t.assertEqual(summarize([], calibrations={"A": Calibration(float("nan"), 0)}), {})
        for bad in (Calibration(float("nan"), 0), Calibration(1, float("inf")), Calibration(float("-inf"), 0)):
            with t.assertRaises(ValueError):
                calibrate(1, bad)
            with t.assertRaises(ValueError):
                summarize(["1,A,2"], calibrations={"A": bad})
    else:
        lines = ["1,A,10", "bad", "2,A,-10", "3,B,20", "4,B,0"]
        t.assertEqual(rows(lines, "F"), [(1, "A", 50), (2, "A", 14), (3, "B", 68)])
        t.assertEqual(summarize(lines, "F"), {"A": (2, 32), "B": (1, 68)})
        t.assertEqual(rows(lines, "C"), [(1, "A", 10), (2, "A", -10), (3, "B", 20)])
        t.assertAlmostEqual(summarize(lines, "K")["A"][1], 273.15)
        t.assertAlmostEqual(rows(lines, "K")[0][2], 283.15)
        # Patch before reloading to support both direct and module-qualified imports.
        from telemetry import export, pipeline, units
        with patch.object(units, "convert", return_value=123.0) as convert:
            importlib.reload(export)
            importlib.reload(pipeline)
            t.assertEqual(export.rows(["1,A,10"], "C"), [(1, "A", 123.0)])
            t.assertEqual(pipeline.summarize(["2,B,20"], "F"), {"B": (1, 123.0)})
            t.assertEqual(convert.call_count, 2)
    for function in (rows, summarize):
        with t.assertRaises(ValueError):
            function([], "c")
