# Benchmark AI usage

Compare workflows on comparable representative tasks, ideally from the same baseline revision in isolated worktrees. Keep acceptance criteria, test environment and relevant settings consistent. Record successful outcomes and failures, not just fast or cheap runs.

| Task | Model/effort | Agents | Usage or tokens | Cost/quota if available | Time | Acceptance tests | Corrections | Notes |
|---|---|---:|---:|---:|---:|---|---:|---|
| [task] | [model] | 1 | | | | | | |

Include all subagent calls, retries and review cycles where measurable. Compare total cost or usage per accepted task, time, correctness and maintainability. Separate cached input, uncached input, output and reasoning tokens where available; do not compare incompatible metrics. Subscription usage and API billing differ. Claude Code `/usage` provides available usage information; check Codex client usage reporting for the installed version.

Start by comparing single balanced-model execution, single lightweight execution and bounded delegation. Adopt a more complex workflow only if measurements justify it. No guaranteed percentage savings.

For a complete experimental protocol, fixed reference tasks, independent evaluation and a CSV recording template, see [BENCHMARKS.md](../../BENCHMARKS.md) and [benchmarks](../../benchmarks/README.md).
