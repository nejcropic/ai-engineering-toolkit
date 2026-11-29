# Python — candidate project rules

Select only applicable rules after inspecting the project. Adapt commands, versions and safety constraints to verified facts. Do not copy this entire template into every project.

- Respect existing supported Python versions, package boundaries, tooling and dependency management (uv, pip, etc. as actually used).
- Type public interfaces where appropriate; prefer plain functions and clear data structures over unnecessary layers.
- Use deterministic tests and suitable mocks; isolate I/O from pure numerical logic where useful.
- Make ownership of threads, tasks, queues, cancellation and shutdown explicit; avoid blocking async/event-loop code.
- For numeric data, check dtype, shape, units, NaN behavior and copies. Profile before vectorizing or moving work to native code.
- Avoid silent exception suppression and unbounded queues; define backpressure and loss semantics.
