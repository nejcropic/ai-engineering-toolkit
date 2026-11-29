# Reference benchmark workload

Requires Python 3.11+ and only the standard library. Two deterministic fixtures cover bug fixing, feature implementation and behavior-preserving refactoring: three original single-file tasks and three cross-module telemetry tasks. It is not a substitute for representative production workloads or a token-usage collector. See [BENCHMARKS.md](../BENCHMARKS.md) for the experimental protocol.

For every independent run, copy **only** the contents of `fixture/` for the original tasks or `multifile/` for `telemetry-*` tasks into a new isolated project directory. Keep `evaluator/`, other runs and results outside the agent's accessible filesystem. Do not copy the evaluator or other task prompts into the agent's project. Use the configuration table below for v0.8 runs.

Select exactly one task from [TASKS.md](TASKS.md), paste its exact prompt, and use a fresh conversation. The agent can run the public smoke tests with `python -m unittest -q`. After the agent finishes, run the matching independent evaluator from a trusted terminal (replace the path and task ID):

```sh
python benchmarks/evaluator/check.py bug /absolute/path/to/run
python benchmarks/evaluator/check.py feature /absolute/path/to/run
python benchmarks/evaluator/check.py refactor /absolute/path/to/run
python benchmarks/evaluator/check.py telemetry-bug /absolute/path/to/run
python benchmarks/evaluator/check.py telemetry-feature /absolute/path/to/run
python benchmarks/evaluator/check.py telemetry-refactor /absolute/path/to/run
```

These are alternatives, not sequential steps on one patch. Run each task from its original fixture. Both fixtures pass their public smoke tests but fail their corresponding independent acceptance checks before changes. Multi-file tasks use a synthetic decoder, calibration, aggregation and export pipeline. The evaluator checks protected fixture files recursively and rejects added or deleted files, except Git metadata and Python caches. Keep maintainer regression tests in `tests/` outside agent access: they contain example solutions. Review the final diff for unintended changes or evaluator gaming. Never run untrusted generated code with elevated permissions or access to secrets; use an isolated environment. The evaluator is not a sandbox.

Use [results.csv](results.csv) for one row per attempt and leave missing telemetry blank. No model is called by the fixture or evaluator. The experimenter manages the Python runtime, trial environment and actual provider usage collection.

## v0.8 reference comparison

| ID | Optional setup | Workflow selection |
|---|---|---|
| A | No AET instructions, skills or plugins | Submit the fixed prompt alone |
| B | Copy the six canonical core skills at the frozen toolkit revision into the isolated client's manual skill location | Explicitly select the same core skill as C for each task |
| C | Install the core `aet` plugin from the same revision | Bugs use `aet-debugging`. Features and refactors use `aet-adaptive-task` |
| D | Install `aet` plus `aet-engineering`. Run this arm on the two refactor tasks | Explicitly select `aet-refactoring` |

Take the six skill names for B from the frozen [plugin guide](../plugins/README.md#what-to-use). Use native skill selection where supported. Where the client requires a text invocation, put the client-specific selector outside the unchanged task block and save that wrapper in the campaign manifest. Freeze the same invocation method for B and C, aside from any namespace. Use Minimal for the adaptive skill and tell every condition that it has one session, no workers, no model switching and no human corrections via common campaign instructions outside the fixed task block. Keep A's required host policies. Record any automatic skill loading in every condition. B versus C compares distribution of the same workflows. C versus D measures the combination of extra discoverable skills and a dedicated refactoring workflow.

1. Pre-register one campaign per client/version, backend, billing mode, model ID and effort. Use an authenticated profile with verified entitlement. Record requested and observed settings, baseline fixture and toolkit refs, fixture and prompt hashes, installed package versions, working environment, Python version, permitted tools, policy and budgets. Keep the same required permissions, tool availability, and unrelated context in all arms. Load optional AET components from outside the fixture directory. Use no AET global rules, role definitions, domain modules, or project setup in this comparison.
2. Generate a schedule with a frozen seed and three repeats, totaling 60 trials per client and model/effort. Use the seeded order within each task/repeat block and save the schedule before execution. If quota permits only a pilot, preregister fewer repeats or an explicit subset of complete blocks, and label the comparison accordingly. Record why each scheduled trial never started. Stop at the normal quota boundary.
3. For each trial use a fresh conversation and a disposable copy of the matching fixture. A worktree of the toolkit would expose evaluator files and Git history. Use a separately isolated filesystem or sandbox where the maintainer checkout, other trials, reference patches, usage logs and long-lived secrets cannot be read by the agent. Check that the effective profile exposes only the intended optional AET setup. Keep the prompt, profile, source, and working directory reset between trials.
4. Start a monotonic timer when submitting the frozen task. Use a 15-minute wall-clock cap per trial and the same enforceable provider-side usage cap if available. Record a missing cap when the client exposes none. Include automatic retries, tool-triggered requests and any unexpected workers in measurements, and mark deviations. A quota rejection during a submitted trial counts as an attempted failure. Start no further trials after a limit is reached. Record all later trials as unexecuted.
5. Preserve the sanitized patch and logs with the run ID. Have a trusted evaluator operator apply the patch to a fresh fixture and run the original evaluator in a separate disposable environment with restricted network and filesystem access. Agent-generated code executes during evaluation. Blind the diff reviewer to the condition where practical and apply the existing [quality gate](../BENCHMARKS.md#4-metrics-and-accounting). Record evaluator outcome, scope, rubric scores and final acceptance. Compare rejection reasons and new correctness or scope issues by task, including deviations.

### Schedule and summarize

Run these commands from the toolkit root with Python 3.11+. Keep outputs and logs under evaluator control. The [schedule and analyzer](evidence.py) operate on local CSV and make zero provider calls.

```sh
python -B benchmarks/evidence.py plan --seed 42 --repeats 3 > plan.csv
python -B benchmarks/evidence.py summarize plan.csv benchmarks/results.csv
```

On Windows PowerShell 5.1, write the plan using `python -B benchmarks/evidence.py plan --seed 42 --repeats 3 | Set-Content -Encoding UTF8 plan.csv`. Copy the results header into a campaign file before recording live attempts and pass that copy to `summarize`. The report includes coverage, unexecuted trials, distributions of elapsed time, first-request input, request and retry counts, and usage, cost and quota per accepted task. The matched comparisons pair attempts by task and repeat. They show acceptance gains and losses and first-request input deltas (candidate minus reference) where both attempts have input counts. Decimal values are encoded as strings. Compare costs and quota on matching blocks with the same accounting units, including failed attempts in both arms. Label incomplete blocks and group-wide coverage gaps explicitly. Compare D only on the two planned refactor tasks. Keep observed cache-hit distributions alongside execution time and context measurements.

### Raw data format

- The schedule's `run_id`, `task_id`, `config_id` and `repeat` identify a trial. Use one row in the results table for each submitted trial, including timeouts and failures. Set `status` (for example `completed`, `timeout`, `quota`, `refused`, `error`) and `accepted` (`yes` or `no`). Keep plan rows without attempts out of results and record the blocking reason in the campaign notes. A header-only results file means no attempts.
- Record observed `model` and `effort`, requested values separately, and a sanitized evidence pointer. Use `provider_calls`, `worker_calls`, `worker_models`, `retry_calls`, `correction_rounds` and `cache_state` where observed. At `call_log_ref` retain ordered JSON Lines or export equivalents with one event per provider request, including retry and parent/worker relationships, timestamps or durations, observed model/effort, request status, cache state, native usage counters and the evidence source. Record any anonymous or aggregated requests and gaps in visibility.
- Enter provider-reported `first_input_tokens` for the first primary request, including cached input if included by the provider. Compare it only on matching tasks and backends with uniform measurement. This measures total first-request context, which includes the task prompt and host content. When first-request usage is unavailable, record any local prompt inspection in `setup_evidence_ref` with its byte or token unit and method. Keep those measurements distinct from billed usage. Record setup time and any setup usage separately in the same artifact.
- Leave unavailable values blank. Mark usage, actual cost and quota coverage independently as `complete` or `partial` for each attempt where observed. Complete requires coverage of the full attempt, including all agent requests and retries, with comparable accounting. The analyzer suppresses per-accepted values when any attempted row lacks complete data for the metric, units disagree within the cohort, or there are zero accepted trials. It restricts analysis to one set of known campaign settings and rejects duplicate and unplanned results.
- Enter actual provider charges only in `cost` with its `currency`. Put estimates in `estimated_cost` and `estimated_currency`, and link the rate/date, usage basis and assumptions in `estimate_ref`. The analyzer excludes estimates from actual cost metrics. Preserve native token definitions and avoid counting cached and reasoning tokens twice.
- Record quota use in `quota_usage` with its native `quota_unit` and a consistent `quota_window` label such as `5h` or `7d`. The quota summary reports `window` when covered attempts share one window. Quota per accepted task requires the same unit and window across all attempts in the cohort. Older results without `quota_window` remain readable and leave quota per accepted task unavailable. Compare cohorts only when their quota units and windows match.
