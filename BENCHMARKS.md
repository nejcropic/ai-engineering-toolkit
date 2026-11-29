# Reproducible AI workflow benchmarking

For CAD workflows, see the optional [SolidCraft manual benchmark](integrations/solidcraft/BENCHMARK.md). It is separate from the Python acceptance evaluator.

The v0.8 reference experiment specifies the manual and native plugin conditions for the [six fixed tasks](benchmarks/TASKS.md). See the [trial protocol and raw data format](benchmarks/README.md#v08-reference-comparison) and the [evidence report](benchmarks/EVIDENCE.md) for observed results and open checks. The configurations below are a general example for experiments outside the v0.8 comparison.

## Objective

Measure verified task outcomes per unit of usage, not prompt length alone. This is a protocol and a small runnable reference workload, not evidence that this toolkit already saves tokens. No live model results are supplied.

## 1. Freeze the experiment

Record toolkit commit/archive version, task baseline commit or fixture hashes, client/version, provider/model ID, reasoning effort, subscription or API mode, date, OS, hardware, Python version, permission mode, enabled tools, instruction files, plugins/skills, context window settings and any known caching behavior. Use sanitized test repositories and mock hardware. Never run real physical operations as part of a benchmark.

For existing repositories, select at least three representative tasks with independently specified observable acceptance criteria (e.g. bug fix, feature, refactor or performance). Freeze prompts and evaluator tests before starting. Use the same baseline revision and dependencies for every run. Avoid making the acceptance criteria depend on a specific implementation. The bundled [reference workload](benchmarks/README.md) includes three small single-file tasks and three cross-module telemetry tasks. These are synthetic workloads; add real project tasks for meaningful conclusions.

## 2. Choose configurations

| ID | Instructions | Primary model | Delegation |
|---|---|---|---|
| A | Existing baseline | Balanced | None |
| B | Toolkit, minimal profile | Same balanced model | None |
| C | Same toolkit profile as B | Lightweight | None |
| D | Same toolkit profile as B | Same balanced model | Optional bounded lightweight workers |

A vs B isolates instruction changes as far as practical. B vs C isolates model selection; B vs D tests delegation. If testing a skill, add a separate condition using the same model and task, replacing the ordinary workflow with that skill. Keep the task requirements identical; only the chosen workflow should change. Do not remove required safety policies from a baseline. For a public fixture without existing instructions, A can use an empty optional instruction set while required client/system policies remain unchanged. Record differences, including discovery metadata and setup overhead.

Compare within each client/provider first. Do not directly compare subscription quota percentages, weighted tokens or provider-specific billing units across providers.

## 3. Run controlled trials

1. Pre-register task IDs, configurations, repetitions, time/usage caps, evaluation rules and stopping conditions. Start with 3 repeats per task/configuration; use 5–10 or more for important decisions. Three tasks × four configurations × three repeats = 36 runs; all six bundled tasks at the same repetition count require 72 runs. A smaller A/B pilot is fine if labeled as such.
2. Use independent clean worktrees or copies and fresh conversations for each run. Do not expose previous patches, evaluation code, solutions (including the toolkit maintainer regression tests in `tests/`) or results to the agent. Hold model settings, available tools and project state constant except for the experimental variable. In a shared global environment, switch only optional instructions/settings safely; do not change permission policies. Record the effective loaded configuration.
3. Randomize configuration order within each task/repetition block using a recorded seed (e.g. Python `random.Random(42).shuffle`). Interleave configurations to reduce date/load/cache bias. Record cache state where available; never claim it was controlled if it wasn't.
4. Start a timer before submitting the frozen task prompt. Run under the same time and budget rules. Define whether correction rounds are allowed; if so, use the same cap and feedback policy for all conditions. Default reference protocol: one autonomous run, no manual corrections, 15-minute wall-clock cap (adjust before the experiment if needed). Record timeout, refusal, incomplete work and unavailable metrics as such.
5. Stop usage accounting after the agent's last verification/report (including all workers and retries). Separately record human review/evaluation time if relevant. Capture actual usage from the provider/client, not an estimate produced by the agent. Retain sanitized usage evidence outside agent-visible directories.
6. Run independent acceptance tests against the produced patch, then review the diff against a fixed quality rubric. Do not let the same agent score its own work. Save the patch and results under a run ID. A reviewer should be blind to the configuration where practical.

## 4. Metrics and accounting

Use [results.csv](benchmarks/results.csv) as one row per attempted run. Blank means unavailable, not zero. Record whether usage covers the complete agent tree. Keep provider-reported counters in their native definitions; some counters overlap (e.g. cached tokens within input, reasoning within output). Normalize only if the provider documents the relationship. The `total_tokens` column is the provider total or a documented non-overlapping sum, never a sum that double-counts categories. `cost` is actual charge in the named currency; quota usage is a separate metric with a named unit. Do not infer token counts from quota percentages or combine overlapping counters. If worker usage is missing, label usage partial; exclude incomplete usage from total-cost comparisons, and report coverage. Record setup tokens/cost separately and optionally amortize over a stated number of tasks.

Primary metrics:

- Acceptance rate = accepted runs / all attempted runs, including timeouts and failures.
- Total usage per accepted task = sum of complete usage across attempted runs / number of accepted runs in that same measured cohort (including failed attempts in the numerator). If any attempts lack complete usage, report the cohort coverage and treat the metric as incomplete; do not present it as an all-run result. Undefined when there are zero accepted runs.
- Cost per accepted task uses the same formula with actual cost in a common currency. For native quota usage per accepted task, record `quota_unit` and `quota_window` for every attempt. Use the same quota unit and accounting window for each cohort and across any cohorts compared.
- Median and range of elapsed time, usage, and rework; report both accepted-only and all-attempt distributions where relevant. Show results per task before pooling so easy tasks do not dominate.
- Relative savings = 100 × (1 − candidate / baseline), using comparable metrics and a positive baseline. Negative savings mean increased usage. Report acceptance rates alongside any savings.

Quality gate: all required tests pass, no protected file or safety violation, no out-of-scope behavior, and no blocking review issue. Review correctness, maintainability, scope and robustness using a consistent rubric: 0 = unacceptable, 1 = material concerns, 2 = acceptable. Record reasons and individual scores. Predefine which scores block acceptance (default: any 0 or a material correctness/safety defect). Do not reward extra changes or lines of code. For performance tasks, measure the actual workload in the same environment, with warmups and multiple repetitions, and enforce correctness before considering speed.

## 5. Interpret and report

Publish configuration details, task list, repetitions, acceptance rates, usage coverage, cost/usage per accepted task, time, review scores, and relevant limitations. Include individual run rows and sanitized patches or reproducible references if permitted. Report uncertainty (ranges or bootstrap intervals with enough data); do not infer significance from a few runs. No cherry-picking successful attempts or mixing incompatible accounting units.

Example decision policy (set before running): retain candidate if acceptance rate is no worse on the tested tasks, no new critical issues appear, and complete measured usage per accepted task decreases by at least 10%. If evidence is sparse or quality drops, keep the simpler baseline and run more trials. This threshold is illustrative, not a guarantee.

For larger workloads, use the same experiment with repository-specific tests and acceptance criteria. The included synthetic workloads do not establish reliability for hardware, concurrency or production code.

See also [usage benchmarking guide](docs/guides/USAGE_BENCHMARKING.md).
