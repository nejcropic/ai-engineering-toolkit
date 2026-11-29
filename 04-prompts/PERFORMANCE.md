# Prompt — performance optimization

Target workload: [representative inputs, rates, duration]
Metric / target: [latency, throughput, allocations, memory, etc.]
Constraints: [correctness, loss, timing, precision, hardware safety]

Measure a reproducible baseline before changes. Locate bottlenecks using appropriate profiling. Implement only justified improvements, preserve semantics and benchmark under comparable conditions. Report workload, environment, baseline and post-change results, variability and trade-offs. Do not claim speedups without measurements; do not run physical hardware without authorization.
