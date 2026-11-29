# Prompt — simplify or refactor

Target: [files/classes]
Problem: [complexity, duplication or maintainability issue]
Preserve: [APIs, behavior, ordering, timing, recovery and safety as relevant]

Identify the minimum useful simplification. Use existing tests and add focused regression coverage when behavior is insufficiently characterized. Remove obsolete code, avoid speculative abstractions, and preserve all invariants. Compare relevant performance if hot paths change. Report simplification, verification and any remaining trade-offs.
