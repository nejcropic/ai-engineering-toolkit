---
name: aet-refactoring
description: "Simplify a bounded implementation while preserving observable behavior and interfaces."
---

# Refactoring

Use only when the task warrants this workflow. Follow project instructions and stay within authorization. For small tasks, use only relevant steps; avoid mandatory delegation or extra reports.

1. Identify current behavior, public APIs and invariants; inspect tests and callers.
2. Establish a safe baseline if practical. Identify complexity that can be removed without losing behavior.
3. Make small coherent edits; avoid unrelated improvements, abstractions and dependencies.
4. Run affected tests, compare edge cases and review the diff. Report changes and behavior that remains unverified.
