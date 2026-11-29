# Prompt — improve verification

Target behavior: [module or contract]
Risk / missing coverage: [known gaps]

Inspect relevant tests and implementation. Add deterministic tests of observable behavior, including meaningful boundary conditions, failures and regressions. Use existing fixtures and mocks where suitable. Do not connect to or actuate physical hardware unless explicitly authorized. Avoid implementation-coupled tests and unnecessary full-suite runs. Do not modify production code unless requested; report defects discovered and actual test outcomes.
