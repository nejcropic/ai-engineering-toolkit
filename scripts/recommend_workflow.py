"""Offline, advisory workflow selection. No client probing or model invocation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIERS = ("fast", "balanced", "strong")
PROFILES = ("minimal", "economy", "balanced", "quality")
CLIENTS = ("codex", "claude-code", "solidcraft", "solidcraft-external")


def load_profiles(path=ROOT / "core/profiles/profiles.json"):
    config = json.loads(Path(path).read_text(encoding="utf-8"))
    if config["schema_version"] != 1 or set(config["profiles"]) != set(PROFILES):
        raise ValueError("unsupported profile configuration")
    for name, profile in config["profiles"].items():
        if (profile["routine_tier"] not in TIERS or profile["complex_tier"] not in TIERS
                or TIERS.index(profile["routine_tier"]) > TIERS.index(profile["complex_tier"])):
            raise ValueError(f"invalid tiers for {name}")
        for key, minimum, maximum in (("max_workers", 0, 2), ("context_target_pct", 1, 99),
                                      ("checkpoint_attempts", 1, 10)):
            value = profile[key]
            if type(value) is not int or not minimum <= value <= maximum:
                raise ValueError(f"invalid {key} for {name}")
    return config["profiles"]


def recommend(*, profile="balanced", complexity="routine", high_risk=False,
              client="codex", available_tiers=(), active_tier=None,
              agents_confirmed=False, delegation_allowed=False,
              independent_work=False, workers_used=0, failed_attempts=0,
              blocker=False, profiles=None):
    """Return a recommendation, based only on explicitly supplied capabilities.

    failed_attempts counts distinct failed hypotheses at the current tier;
    keep total attempt history across model/session changes. workers_used counts
    all worker invocations for the task, including retries.
    """
    if profile not in PROFILES or client not in CLIENTS or complexity not in ("routine", "complex"):
        raise ValueError("invalid profile, client or complexity")
    available = set(available_tiers)
    if not available.issubset(TIERS) or active_tier not in (None, *TIERS):
        raise ValueError("unknown model tier")
    if any(type(v) is not int or v < 0 for v in (workers_used, failed_attempts)):
        raise ValueError("attempt and worker counts must be non-negative integers")
    defaults = (load_profiles() if profiles is None else profiles)[profile]
    minimum = "strong" if high_risk else defaults[f"{complexity}_tier"]
    required = TIERS.index(minimum)
    if active_tier is not None and failed_attempts:
        required = max(required, TIERS.index(active_tier))
    verification = "independent" if high_risk else "regression" if complexity == "complex" else "targeted"
    result = dict(profile=profile, client=client, minimum_tier=minimum,
                  recommended_tier=None, action="confirm_capabilities", reason="no verified qualifying tier",
                  worker_allowance=0, verification=verification,
                  context_target_pct=defaults["context_target_pct"],
                  checkpoint_attempts=defaults["checkpoint_attempts"], advisory_only=True)
    if blocker:
        result.update(action="resolve_blocker", reason="environment or permission blocker; no escalation")
        return result
    if failed_attempts >= defaults["checkpoint_attempts"]:
        if active_tier is None:
            result.update(reason="confirm active tier before escalation")
            return result
        if active_tier == "strong":
            result.update(action="stop", reason="strong tier exhausted; report unresolved evidence")
            return result
        required = max(required, TIERS.index(active_tier) + 1)
    result["minimum_tier"] = TIERS[required]
    selected = next((tier for tier in TIERS[required:] if tier in available), None)
    if selected is None:
        if available:
            result.update(action="request_model_or_stop", reason="verified tiers do not meet requirement")
        return result
    result.update(recommended_tier=selected,
                  action="continue" if active_tier == selected else "recommend_model_selection",
                  reason="lowest verified tier meeting task and escalation requirement")
    if (client != "solidcraft" and agents_confirmed and delegation_allowed and independent_work):
        result["worker_allowance"] = max(0, defaults["max_workers"] - workers_used)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="balanced")
    parser.add_argument("--complexity", choices=("routine", "complex"), default="routine")
    parser.add_argument("--client", choices=CLIENTS, default="codex")
    parser.add_argument("--available-tiers", nargs="*", choices=TIERS, default=[])
    parser.add_argument("--active-tier", choices=TIERS)
    for flag in ("high-risk", "agents-confirmed", "delegation-allowed", "independent-work", "blocker"):
        parser.add_argument(f"--{flag}", action="store_true")
    parser.add_argument("--workers-used", type=int, default=0)
    parser.add_argument("--failed-attempts", type=int, default=0)
    args = parser.parse_args(argv)
    try:
        result = recommend(**vars(args))
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
