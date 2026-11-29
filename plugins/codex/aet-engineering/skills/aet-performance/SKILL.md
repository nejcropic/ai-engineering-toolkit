---
name: aet-performance
description: "Profile and improve a measured latency, throughput, memory or resource bottleneck."
---

# Performance

Use only when the task warrants this workflow. Follow project instructions and stay within authorization. For small tasks, use only relevant steps; avoid mandatory delegation or extra reports.

1. Define representative workload, metric, target and correctness constraints. Measure a reproducible baseline (warmup, repeats, environment and variability as relevant).
2. Profile to identify the bottleneck; distinguish CPU, I/O, allocation and synchronization costs.
3. Make one justified change at a time; preserve semantics, timing limits and data integrity.
4. Re-run the same workload and correctness checks. Report baseline, result, variability and trade-offs. Without comparable evidence, report hypotheses only.
