"""Maintainer regression tests; never expose these reference patches to benchmark agents."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / "11-benchmarks"
CHECK = ROOT / "evaluator" / "check.py"
TASKS = ("bug", "feature", "refactor", "telemetry-bug", "telemetry-feature", "telemetry-refactor")


class EvaluatorTests(unittest.TestCase):
    def fixture(self, task):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        run = Path(temp.name) / "run"
        shutil.copytree(ROOT / ("multifile" if task.startswith("telemetry-") else "fixture"), run)
        return run

    def evaluate(self, task, run, success, message=None):
        result = subprocess.run([sys.executable, "-B", str(CHECK), task, str(run)],
                                capture_output=True, text=True, timeout=30)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode == 0, success, output)
        if message:
            self.assertIn(message, output)

    def solution(self, task, run):
        if task == "bug":
            p = run / "metrics.py"
            p.write_text(p.read_text().replace("if value]", "if value is not None]"))
        elif task == "feature":
            p = run / "filters.py"
            p.write_text(p.read_text() + '''\n\ndef moving_average(values, window):
    if window <= 0:
        raise ValueError("window must be positive")
    return [sum(values[i:i + window]) / window for i in range(len(values) - window + 1)]
''')
        elif task == "refactor":
            (run / "conversion.py").write_text('''def convert_readings(values, unit):
    converters = {"C": lambda x: x, "F": lambda x: x * 9 / 5 + 32, "K": lambda x: x + 273.15}
    if unit not in converters:
        raise ValueError("unsupported unit")
    return [None if x is None else converters[unit](x) for x in values]
''')
        elif task == "telemetry-bug":
            decoder = run / "telemetry/decoder.py"
            decoder.write_text(decoder.read_text().replace("not timestamp_ms or ", "").replace("not value or ", ""))
            pipeline = run / "telemetry/pipeline.py"
            pipeline.write_text(pipeline.read_text().replace(" or not reading.raw", ""))
        elif task == "telemetry-feature":
            calibration = run / "telemetry/calibration.py"
            calibration.write_text(calibration.read_text() + '''\n\ndef calibrate(value, calibration):
    from math import isfinite
    if not isfinite(calibration.gain) or not isfinite(calibration.offset):
        raise ValueError("non-finite calibration")
    return value * calibration.gain + calibration.offset
''')
            pipeline = run / "telemetry/pipeline.py"
            text = pipeline.read_text().replace("from .decoder import decode", "from .decoder import decode\nfrom .calibration import Calibration, calibrate")
            text = text.replace('def summarize(lines, unit="C"):', 'def summarize(lines, unit="C", *, calibrations=None):')
            text = text.replace("        values.setdefault", "        config = (calibrations or {}).get(reading.channel, Calibration())\n        values.setdefault")
            pipeline.write_text(text.replace("_converted(reading.raw, unit)", "_converted(calibrate(reading.raw, config), unit)"))
        else:
            for module in ("pipeline", "export"):
                p = run / f"telemetry/{module}.py"
                s = p.read_text()
                start, stop = s.index("def _converted"), s.index("\n\ndef ", s.index("def _converted") + 1)
                s = s[:start] + s[stop + 2:]
                p.write_text(s.replace("from .decoder import decode", "from .decoder import decode\nfrom .units import convert").replace("_converted(", "convert("))

    def test_original_fixtures_fail_independent_acceptance(self):
        for task in TASKS:
            with self.subTest(task=task):
                run = self.fixture(task)
                smoke = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=run,
                                       capture_output=True, text=True, timeout=30)
                self.assertEqual(smoke.returncode, 0, smoke.stderr)
                self.evaluate(task, run, False)

    def test_all_valid_reference_patches_pass(self):
        for task in TASKS:
            with self.subTest(task=task):
                run = self.fixture(task)
                self.solution(task, run)
                self.evaluate(task, run, True, f"PASS: {task}")

    def test_protected_file_change_is_rejected(self):
        run = self.fixture("bug")
        self.solution("bug", run)
        (run / "test_smoke.py").write_text("# removed tests\n")
        self.evaluate("bug", run, False, "Protected file changed: test_smoke.py")

    def test_nested_protected_file_change_is_rejected(self):
        run = self.fixture("telemetry-bug")
        self.solution("telemetry-bug", run)
        path = run / "telemetry/units.py"
        path.write_text(path.read_text() + "\n# unrelated edit\n")
        self.evaluate("telemetry-bug", run, False, "Protected file changed: telemetry/units.py")

    def test_nested_extra_file_is_rejected(self):
        run = self.fixture("telemetry-feature")
        self.solution("telemetry-feature", run)
        (run / "telemetry/extra.py").write_text("# unexpected\n")
        self.evaluate("telemetry-feature", run, False, "Unexpected files")

    def test_missing_target_is_rejected(self):
        run = self.fixture("feature")
        (run / "filters.py").unlink()
        self.evaluate("feature", run, False, "Missing files")

    def test_git_metadata_and_caches_are_allowed(self):
        run = self.fixture("bug")
        self.solution("bug", run)
        (run / ".git").write_text("gitdir: elsewhere\n")
        (run / "__pycache__").mkdir()
        (run / "__pycache__/ignored.pyc").write_bytes(b"cache")
        self.evaluate("bug", run, True)

    def test_iteration_in_helper_is_rejected(self):
        run = self.fixture("refactor")
        self.solution("refactor", run)
        p = run / "conversion.py"
        text = p.read_text().replace("    return [None if x is None else converters[unit](x) for x in values]",
                                     "    return helper(values, converters[unit])\n\ndef helper(values, convert):\n    return [None if x is None else convert(x) for x in values]")
        p.write_text(text)
        self.evaluate("refactor", run, False, "Iteration must be inside convert_readings")

    def test_telemetry_partial_zero_fix_is_rejected(self):
        run = self.fixture("telemetry-bug")
        self.solution("telemetry-bug", run)
        shutil.copyfile(ROOT / "multifile/telemetry/pipeline.py", run / "telemetry/pipeline.py")
        self.evaluate("telemetry-bug", run, False)

    def test_telemetry_partial_refactor_is_rejected(self):
        run = self.fixture("telemetry-refactor")
        self.solution("telemetry-refactor", run)
        shutil.copyfile(ROOT / "multifile/telemetry/export.py", run / "telemetry/export.py")
        self.evaluate("telemetry-refactor", run, False)


if __name__ == "__main__":
    unittest.main()
