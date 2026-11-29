"""Independent fixture evaluator; run outside the agent workspace."""
import ast
import importlib
from pathlib import Path
import subprocess
import sys
import unittest

from telemetry_checks import check_telemetry

ROOT = Path(__file__).resolve().parents[1]
TASKS = {
    "bug": ("fixture", {"metrics.py"}),
    "feature": ("fixture", {"filters.py"}),
    "refactor": ("fixture", {"conversion.py"}),
    "telemetry-bug": ("multifile", {"telemetry/decoder.py", "telemetry/pipeline.py"}),
    "telemetry-feature": ("multifile", {"telemetry/calibration.py", "telemetry/pipeline.py"}),
    "telemetry-refactor": ("multifile", {"telemetry/pipeline.py", "telemetry/export.py"}),
}


def inventory(root):
    """Inventory files recursively; ignore only Git metadata and Python caches."""
    files = {}
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if relative.parts[0] == ".git" or "__pycache__" in relative.parts:
            continue
        if path.is_symlink():
            raise AssertionError(f"Unexpected symlink: {relative}")
        if path.is_file():
            files[relative.as_posix()] = path
    return files


def check_scope(baseline, run, allowed):
    expected, actual = inventory(baseline), inventory(run)
    if expected.keys() != actual.keys():
        raise AssertionError(f"Unexpected files: {sorted(actual.keys() - expected.keys())}; "
                             f"Missing files: {sorted(expected.keys() - actual.keys())}")
    for name in expected.keys() - allowed:
        if expected[name].read_bytes() != actual[name].read_bytes():
            raise AssertionError(f"Protected file changed: {name}")


def check(task, run):
    fixture, allowed = TASKS[task]
    check_scope(ROOT / fixture, run, allowed)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=run, check=True, timeout=60)
    sys.path.insert(0, str(run))
    if task.startswith("telemetry-"):
        check_telemetry(task)
        print(f"PASS: {task}")
        return
    target = next(iter(allowed))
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
        iterations = [n for n in ast.walk(tree) if isinstance(n, loops)]
        t.assertEqual(len(iterations), 1, "Expected one explicit iteration in module")
        functions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "convert_readings"]
        t.assertEqual(len(functions), 1)
        # A loop in a helper nested inside the function is not the function's own loop.
        def owned_nodes(node):
            for child in ast.iter_child_nodes(node):
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
                    continue
                yield child
                yield from owned_nodes(child)
        t.assertIn(iterations[0], list(owned_nodes(functions[0])), "Iteration must be inside convert_readings")
    print(f"PASS: {task}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in TASKS:
        raise SystemExit(f"Usage: check.py {{{'|'.join(TASKS)}}} RUN_DIRECTORY")
    check(sys.argv[1], Path(sys.argv[2]).resolve())
