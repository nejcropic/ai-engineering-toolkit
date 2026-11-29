import csv
import io
import json
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]


def cli(*args):
    return subprocess.run(
        [sys.executable, "-B", str(ROOT / "benchmarks/evidence.py"), *args],
        capture_output=True, text=True,
    )


def test_plan_repeats_all_relevant_conditions_in_deterministic_blocks():
    first = cli("plan", "--seed", "42", "--repeats", "3")
    assert first.returncode == 0, first.stderr
    assert first.stdout == cli("plan", "--seed", "42", "--repeats", "3").stdout
    rows = list(csv.DictReader(io.StringIO(first.stdout)))
    assert len(rows) == len({row["run_id"] for row in rows}) == 60
    for task in ("bug", "feature", "refactor", "telemetry-bug", "telemetry-feature", "telemetry-refactor"):
        expected = {"A", "B", "C", "D"} if task.endswith("refactor") else {"A", "B", "C"}
        for repeat in ("1", "2", "3"):
            block = [row for row in rows if row["task_id"] == task and row["repeat"] == repeat]
            assert {row["config_id"] for row in block} == expected
            assert len(block) == len(expected)


@pytest.mark.parametrize("second_coverage,expected_cost", [("complete", "0.50"), ("partial", None)])
def test_analysis_counts_failed_attempts_and_withholds_partial_cost(tmp_path, second_coverage, expected_cost):
    plan = tmp_path / "plan.csv"
    schedule = cli("plan", "--repeats", "2")
    assert schedule.returncode == 0, schedule.stderr
    plan.write_text(schedule.stdout, encoding="utf-8")
    result = tmp_path / "results.csv"
    with (ROOT / "benchmarks/results.csv").open(encoding="utf-8") as template:
        fields = next(csv.reader(template))
    with result.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for repeat, accepted, cost, coverage, elapsed in (
            (1, "yes", "0.20", "complete", "10"), (2, "no", "0.30", second_coverage, "20"),
        ):
            writer.writerow(dict(run_id=f"bug-A-{repeat}", task_id="bug", config_id="A", repeat=repeat,
                                 accepted=accepted, elapsed_seconds=elapsed, cost=cost, currency="USD",
                                 usage_coverage=coverage, cost_coverage=coverage,
                                 estimated_cost="99.00", estimated_currency="USD",
                                 status="completed" if accepted == "yes" else "timeout"))
    report = cli("summarize", str(plan), str(result))
    assert report.returncode == 0, report.stderr
    cohorts = {(row["task_id"], row["config_id"]): row for row in json.loads(report.stdout)}
    baseline = cohorts["bug", "A"]
    assert baseline["attempted"] == 2
    assert baseline["accepted"] == 1
    assert baseline["elapsed_seconds"]["median"] == "15"
    assert baseline["cost"]["covered"] == (2 if expected_cost else 1)
    assert baseline["cost"]["per_accepted"] == expected_cost
    assert cohorts["bug", "B"]["unexecuted"] == 2
    assert cohorts["bug", "B"]["acceptance_rate"] is None
    with result.open("a", encoding="utf-8", newline="") as output:
        csv.DictWriter(output, fieldnames=fields).writerow(
            dict(run_id="bug-A-1", task_id="bug", config_id="A", repeat=1, accepted="yes")
        )
    duplicate = cli("summarize", str(plan), str(result))
    assert duplicate.returncode != 0
    assert "duplicate" in duplicate.stderr


def test_analysis_compares_regressions_only_on_matched_attempts(tmp_path):
    plan = tmp_path / "plan.csv"
    schedule = cli("plan", "--repeats", "3")
    assert schedule.returncode == 0, schedule.stderr
    plan.write_text(schedule.stdout, encoding="utf-8")
    results = tmp_path / "results.csv"
    results.write_text(
        "run_id,task_id,config_id,repeat,accepted,status,first_input_tokens,retry_calls\n"
        "bug-A-1,bug,A,1,yes,completed,100,0\n"
        "bug-B-1,bug,B,1,no,timeout,120,1\n"
        "bug-A-2,bug,A,2,no,completed,90,0\n"
        "bug-B-2,bug,B,2,yes,completed,110,0\n"
        "bug-B-3,bug,B,3,no,timeout,999,2\n",
        encoding="utf-8",
    )
    report = cli("summarize", str(plan), str(results))
    assert report.returncode == 0, report.stderr
    candidate = next(row for row in json.loads(report.stdout)
                     if (row["task_id"], row["config_id"]) == ("bug", "B"))
    assert candidate["matched_against_A"] == {
        "attempt_pairs": 2,
        "acceptance_losses": 1,
        "acceptance_gains": 1,
        "first_input_token_delta": {"covered": 2, "median": "20", "min": "20", "max": "20"},
    }
    assert candidate["retry_calls"]["median"] == "1"
