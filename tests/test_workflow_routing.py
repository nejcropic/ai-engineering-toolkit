import json
from pathlib import Path
import subprocess
import sys

import pytest

from scripts.recommend_workflow import PROFILES, TIERS, load_profiles, recommend

ROOT = Path(__file__).resolve().parents[1]


def route(**kwargs):
    return recommend(**{"available_tiers": TIERS, **kwargs})


@pytest.mark.parametrize(
    ("name", "routine_tier", "complex_tier"),
    [
        ("minimal", "fast", "balanced"),
        ("economy", "fast", "balanced"),
        ("balanced", "fast", "balanced"),
        ("quality", "balanced", "strong"),
    ],
)
def test_profiles_routine_and_complex(name, routine_tier, complex_tier):
    assert route(profile=name)["recommended_tier"] == routine_tier
    assert route(profile=name, complexity="complex")["recommended_tier"] == complex_tier


@pytest.mark.parametrize("profile", PROFILES)
def test_high_risk_overrides_all_profiles(profile):
    result = route(profile=profile, high_risk=True)
    assert result["recommended_tier"] == "strong"
    assert result["verification"] == "independent"


def test_unavailable_strong_does_not_downgrade():
    result = route(high_risk=True, available_tiers=("fast", "balanced"))
    assert result["action"] == "request_model_or_stop"
    assert result["recommended_tier"] is None


def test_unknown_capabilities():
    result = recommend(agents_confirmed=True, delegation_allowed=True, independent_work=True)
    assert result["action"] == "confirm_capabilities"
    assert result["worker_allowance"] == 0


def test_select_available_higher_tier():
    assert route(available_tiers=("balanced",))["recommended_tier"] == "balanced"


def test_checkpoint_escalates():
    assert route(profile="minimal", active_tier="fast", failed_attempts=1)["recommended_tier"] == "balanced"
    assert route(active_tier="balanced", failed_attempts=2)["recommended_tier"] == "strong"


def test_checkpoint_does_not_downgrade():
    assert route(active_tier="balanced", failed_attempts=1)["recommended_tier"] == "balanced"


def test_missing_active_tier_at_checkpoint():
    assert route(failed_attempts=2)["action"] == "confirm_capabilities"


def test_stop_at_strong():
    assert route(active_tier="strong", failed_attempts=2)["action"] == "stop"


def test_environment_blocker():
    result = route(
        blocker=True, active_tier="fast", failed_attempts=4,
        agents_confirmed=True, delegation_allowed=True, independent_work=True,
    )
    assert result["action"] == "resolve_blocker"
    assert result["worker_allowance"] == 0


def test_worker_gates():
    gates = dict(agents_confirmed=True, delegation_allowed=True, independent_work=True)
    for gate in gates:
        assert route(**{**gates, gate: False})["worker_allowance"] == 0, gate
    assert route(**gates)["worker_allowance"] == 2
    assert route(profile="minimal", **gates)["worker_allowance"] == 0
    assert route(profile="economy", **gates)["worker_allowance"] == 1


def test_worker_allowance_counts_retries():
    gates = dict(agents_confirmed=True, delegation_allowed=True, independent_work=True)
    assert route(workers_used=1, **gates)["worker_allowance"] == 1
    assert route(workers_used=4, **gates)["worker_allowance"] == 0


def test_solidcraft_no_assumed_agents():
    gates = dict(agents_confirmed=True, delegation_allowed=True, independent_work=True)
    assert route(client="solidcraft", **gates)["worker_allowance"] == 0
    assert route(client="solidcraft-external", **gates)["worker_allowance"] == 2


@pytest.mark.parametrize(
    ("option", "value"),
    [("workers_used", -1), ("failed_attempts", -1), ("profile", "unknown"), ("available_tiers", ["unknown"])],
)
def test_validation(option, value):
    with pytest.raises(ValueError):
        route(**{option: value})


def test_profile_docs_synchronized():
    docs = (ROOT / "core/profiles/README.md").read_text(encoding="utf-8")
    for name, profile in load_profiles().items():
        row = (
            f"| {name.title()} | {profile['routine_tier']} / {profile['complex_tier']} | "
            f"{profile['max_workers']} | {profile['context_target_pct']}% | {profile['checkpoint_attempts']} |"
        )
        assert row in docs


def test_cli():
    result = subprocess.run(
        [sys.executable, "-B", str(ROOT / "scripts/recommend_workflow.py"),
         "--high-risk", "--available-tiers", "fast", "strong", "--active-tier", "strong"],
        check=True, capture_output=True, text=True,
    )
    assert json.loads(result.stdout)["action"] == "continue"


def test_cli_rejects_negative_counts():
    result = subprocess.run(
        [sys.executable, "-B", str(ROOT / "scripts/recommend_workflow.py"), "--workers-used", "-1"],
        capture_output=True, text=True,
    )
    assert result.returncode != 0
