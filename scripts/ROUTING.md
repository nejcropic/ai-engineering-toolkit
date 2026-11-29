# Offline routing adviser

Optional Python 3.11+ tool for maintainers and users. No external dependencies, network, model invocation or writes. It does not classify natural language or discover models. Supply the actual verified capabilities and your own engineering risk assessment. The primary policy is [routing](../core/policies/ROUTING.md).

```sh
python scripts/recommend_workflow.py --profile economy --complexity complex --client claude-code --available-tiers fast balanced strong --active-tier balanced --agents-confirmed --delegation-allowed --independent-work
```

The JSON recommends a tier, action, total remaining worker allowance, verification level and context target. The worker allowance is a ceiling, not a recommendation to spawn that many agents. For high risk add `--high-risk`, even when the change looks routine. For an environment or permission blocker use `--blocker`. For failed distinct hypotheses at the current tier supply `--failed-attempts N` and `--active-tier`; retain cumulative attempt history separately. Use `--workers-used N` for all previous worker invocations on this task. The adviser never automatically switches or delegates; apply decisions via native controls only if authorized. In-app SolidCraft does not assume coding agents; use `solidcraft-external` for a verified external host. With no verified available tiers, the default response requests capability confirmation.

Run focused offline tests from the repository root:

```sh
python -B -m unittest discover -s tests -p test_workflow_routing.py -v
```

The heuristics are not evidence of model performance or token savings. Revisit them with controlled benchmark results. The script reports a recommendation, not a hard context/token budget, and does not enforce safety, permissions or cost caps.
