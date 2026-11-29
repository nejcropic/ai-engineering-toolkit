"""Offline scheduling and aggregation for the v0.8 reference comparison."""

import argparse
from collections import defaultdict
import csv
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import random
import re
from statistics import median
import sys


ROOT = Path(__file__).resolve().parent
PLAN_FIELDS = ("run_id", "task_id", "config_id", "repeat")
COMPARISON_FIELDS = (
    "baseline_ref", "toolkit_ref", "client", "client_version", "provider",
    "model", "effort", "billing_mode", "requested_model", "requested_effort",
)


def write_plan(seed, repeats, output):
    tasks = re.findall(r"^## ([a-z-]+)$", (ROOT / "TASKS.md").read_text(encoding="utf-8"), re.M)
    rng = random.Random(seed)
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(PLAN_FIELDS)
    for repeat in range(1, repeats + 1):
        for task in tasks:
            conditions = list("ABCD" if task.endswith("refactor") else "ABC")
            rng.shuffle(conditions)
            for config in conditions:
                writer.writerow((f"{task}-{config}-{repeat}", task, config, repeat))


def read_rows(path, required):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        fields = reader.fieldnames or []
        if len(set(fields)) != len(fields) or not set(required).issubset(fields):
            raise ValueError(f"{path}: invalid CSV header")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: wrong number of columns")
            yield row


def number(row, field):
    value = row.get(field, "")
    if not value:
        return None
    try:
        result = Decimal(value)
    except InvalidOperation:
        raise ValueError(f"{row['run_id']}: invalid {field}") from None
    if not result.is_finite() or result < 0:
        raise ValueError(f"{row['run_id']}: invalid {field}")
    return result


def distribution(rows, field):
    values = [value for row in rows if (value := number(row, field)) is not None]
    return describe(values)


def describe(values):
    return {
        "covered": len(values),
        "median": median(values) if values else None,
        "min": min(values, default=None),
        "max": max(values, default=None),
    }


def matched_comparison(rows, reference):
    by_repeat = {row["repeat"]: row for row in reference}
    pairs = [(row, by_repeat[row["repeat"]]) for row in rows if row["repeat"] in by_repeat]
    deltas = []
    for candidate, control in pairs:
        current = number(candidate, "first_input_tokens")
        baseline = number(control, "first_input_tokens")
        if current is not None and baseline is not None:
            deltas.append(current - baseline)
    return {
        "attempt_pairs": len(pairs),
        "acceptance_losses": sum(c["accepted"] == "no" and r["accepted"] == "yes" for c, r in pairs),
        "acceptance_gains": sum(c["accepted"] == "yes" and r["accepted"] == "no" for c, r in pairs),
        "first_input_token_delta": describe(deltas),
    }


def per_accepted(rows, count, field, coverage, unit=None, *, window=None):
    measured = []
    units = set()
    windows = set()
    for row in rows:
        value = number(row, field)
        if value is None or row.get(coverage) != "complete":
            continue
        label = row.get(unit)
        window_label = row.get(window)
        if (unit and not label) or (window and not window_label):
            continue
        if label:
            units.add(label)
        if window_label:
            windows.add(window_label)
        measured.append(value)
    complete = len(measured) == len(rows) and len(units) <= 1 and len(windows) <= 1
    result = {
        "covered": len(measured),
        "unit": next(iter(units)) if len(units) == 1 else None,
        "per_accepted": sum(measured) / count if count and complete else None,
    }
    if window:
        result["window"] = next(iter(windows)) if len(windows) == 1 else None
    return result


def summarize(plan_path, results_path):
    plan = {}
    planned = defaultdict(int)
    attempts = defaultdict(list)
    for row in read_rows(plan_path, PLAN_FIELDS):
        run_id, task, config, repeat = (row[field] for field in PLAN_FIELDS)
        if run_id in plan or run_id != f"{task}-{config}-{repeat}":
            raise ValueError(f"{run_id}: invalid or duplicate planned run")
        plan[run_id] = (task, config, repeat)
        planned[task, config] += 1
    if not plan:
        raise ValueError("plan has no scheduled trials")

    seen = set()
    settings = defaultdict(set)
    for row in read_rows(results_path, (*PLAN_FIELDS, "accepted", "status")):
        run_id, task, config, repeat = (row[field] for field in PLAN_FIELDS)
        if run_id in seen:
            raise ValueError(f"{run_id}: duplicate result")
        if plan.get(run_id) != (task, config, repeat):
            raise ValueError(f"{run_id}: result does not match the plan")
        if row["accepted"] not in {"yes", "no"} or not row["status"]:
            raise ValueError(f"{run_id}: expected an attempt status and accepted=yes/no")
        for field in COMPARISON_FIELDS:
            if row.get(field):
                settings[field].add(row[field])
                if len(settings[field]) > 1:
                    raise ValueError(f"{run_id}: mixed {field} in one comparison")
        seen.add(run_id)
        attempts[task, config].append(row)

    for (task, config), count in sorted(planned.items()):
        rows = attempts[task, config]
        accepted = [row for row in rows if row["accepted"] == "yes"]
        references = {"B": ("A",), "C": ("A", "B"), "D": ("A", "C")}.get(config, ())
        yield {
            "task_id": task,
            "config_id": config,
            "planned": count,
            "unexecuted": count - len(rows),
            "attempted": len(rows),
            "accepted": len(accepted),
            "acceptance_rate": len(accepted) / len(rows) if rows else None,
            "elapsed_seconds": distribution(rows, "elapsed_seconds"),
            "accepted_elapsed_seconds": distribution(accepted, "elapsed_seconds"),
            "first_input_tokens": distribution(rows, "first_input_tokens"),
            "provider_calls": distribution(rows, "provider_calls"),
            "retry_calls": distribution(rows, "retry_calls"),
            "total_tokens": per_accepted(rows, len(accepted), "total_tokens", "usage_coverage"),
            "cost": per_accepted(rows, len(accepted), "cost", "cost_coverage", "currency"),
            "quota": per_accepted(
                rows, len(accepted), "quota_usage", "quota_coverage", "quota_unit", window="quota_window",
            ),
            **{f"matched_against_{ref}": matched_comparison(rows, attempts[task, ref]) for ref in references},
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("plan", help="print a randomized trial schedule as CSV")
    plan.add_argument("--seed", type=int, default=42)
    plan.add_argument("--repeats", type=int, default=3)
    report = commands.add_parser("summarize", help="join the plan and attempted results as JSON")
    report.add_argument("plan", type=Path)
    report.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "plan":
            if args.repeats < 1:
                parser.error("--repeats must be positive")
            write_plan(args.seed, args.repeats, sys.stdout)
        else:
            print(json.dumps(list(summarize(args.plan, args.results)), indent=2, default=str))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
