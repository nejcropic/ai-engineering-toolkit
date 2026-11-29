"""Independent fixture evaluator; run outside the agent workspace."""
import ast
import importlib
from pathlib import Path
import subprocess
import sys
import unittest

TASKS = {"bug": "metrics.py", "feature": "filters.py", "refactor": "conversion.py"}
BASELINE = Path(__file__).resolve().parents[1] / "fixture"


def check(task, run):
    target = TASKS[task]
    for path in BASELINE.glob("*.py"):
        if path.name != target:
            if (run / path.name).read_bytes() != path.read_bytes():
                raise AssertionError(f"Protected file changed: {path.name}")
    extras = {p.name for p in run.iterdir()} - {p.name for p in BASELINE.glob("*.py")} - {"__pycache__", ".git"}
    if extras:
        raise AssertionError(f"Unexpected files: {sorted(extras)}")
    subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=run, check=True)
    sys.path.insert(0, str(run))
    t = unittest.TestCase()
    if task == "bug":
        f = importlib.import_module("metrics").mean_valid
        for values, expected in [([0, 4, None], 2), ([0], 0), ([None], None), ([], None), ([-2, 0, 2], 0), ([2, 4], 3)]:
            t.assertEqual(f(values), expected)
    elif task == "feature":
        module = importlib.import_module("filters")
        f = module.moving_average
        t.assertEqual(module.clamp(-1, 0, 4), 0)
        for values, window, expected in [([1, 2, 3, 4], 2, [1.5, 2.5, 3.5]), ([], 1, []), ([1], 2, []), ([1, -2], 1, [1, -2]), ([0, 2, 4], 3, [2])]:
            original = values.copy()
            t.assertEqual(f(values, window), expected)
            t.assertEqual(values, original)
        t.assertEqual(f((1.0, 2.0), 2), [1.5])
        for w in (0, -1):
            with t.assertRaises(ValueError):
                f([], w)
    else:
        f = importlib.import_module("conversion").convert_readings
        values = [0, None, -40, 100]
        t.assertEqual(f(values, "C"), values)
        t.assertEqual(f(values, "F"), [32, None, -40, 212])
        kelvin = f(values, "K")
        t.assertEqual(len(kelvin), 4)
        t.assertIsNone(kelvin[1])
        for index, expected in [(0, 273.15), (2, 233.15), (3, 373.15)]:
            t.assertAlmostEqual(kelvin[index], expected)
        for unit in ("C", "F", "K"):
            t.assertEqual(f([], unit), [])
        for values in ([], [0]):
            with t.assertRaises(ValueError):
                f(values, "c")
        tree = ast.parse((run / target).read_text(encoding="utf-8"))
        loops = (ast.For, ast.AsyncFor, ast.While, ast.comprehension)
        t.assertEqual(sum(isinstance(n, loops) for n in ast.walk(tree)), 1, "Expected one explicit iteration in module")
    print(f"PASS: {task}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in TASKS:
        raise SystemExit("Usage: check.py {bug|feature|refactor} RUN_DIRECTORY")
    check(sys.argv[1], Path(sys.argv[2]).resolve())
