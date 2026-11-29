# Reference benchmark workload

Requires Python 3.11+ and only the standard library. Two deterministic fixtures cover bug fixing, feature implementation and behavior-preserving refactoring: three original single-file tasks and three cross-module telemetry tasks. It is not a substitute for representative production workloads or a token-usage collector. See [BENCHMARKS.md](../BENCHMARKS.md) for the experimental protocol.

For every independent run, copy **only** the contents of `fixture/` for the original tasks or `multifile/` for `telemetry-*` tasks into a new isolated project directory. Keep `evaluator/`, other runs and results outside the agent's accessible workspace (use appropriate client permissions). For the reference workload, condition B uses only the toolkit global instruction file; do not run project setup in the fixture. Record that fact and use the matching benchmark condition. Project setup and domain-template benefits can be evaluated separately on real repositories with frozen baseline and candidate setup files. Do not copy the evaluator or other task prompts into the agent's project.

Select exactly one task from [TASKS.md](TASKS.md), paste its exact prompt, and use a fresh conversation. The agent can run the public smoke tests with `python -m unittest -q`. After the agent finishes, run the matching independent evaluator from a trusted terminal (replace the path and task ID):

```sh
python 11-benchmarks/evaluator/check.py bug /absolute/path/to/run
python 11-benchmarks/evaluator/check.py feature /absolute/path/to/run
python 11-benchmarks/evaluator/check.py refactor /absolute/path/to/run
python 11-benchmarks/evaluator/check.py telemetry-bug /absolute/path/to/run
python 11-benchmarks/evaluator/check.py telemetry-feature /absolute/path/to/run
python 11-benchmarks/evaluator/check.py telemetry-refactor /absolute/path/to/run
```

These are alternatives, not sequential steps on one patch. Run each task from its original fixture. Both fixtures pass their public smoke tests but fail their corresponding independent acceptance checks before changes. Multi-file tasks use a synthetic decoder, calibration, aggregation and export pipeline. The evaluator checks protected fixture files recursively and rejects added or deleted files, except Git metadata and Python caches. Keep maintainer regression tests in `tests/` outside agent access: they contain example solutions. Review the final diff for unintended changes or evaluator gaming. Never run untrusted generated code with elevated permissions or access to secrets; use an isolated environment. The evaluator is not a sandbox.

Use [results.csv](results.csv) for one row per attempt; fill only observed values and record missing usage. No model is called by the fixture or evaluator. Python runtime, dependency setup and actual provider usage collection are managed by the experimenter.
