---
name: aet-code-review
description: "Review a specified change for correctness, regressions, security, reliability and safety."
---

# Code Review

Use only when the task warrants this workflow. Follow project instructions and stay within authorization. For small tasks, use only relevant steps; avoid mandatory delegation or extra reports.

1. Identify the diff, requirements and affected interfaces. Read relevant dependencies only.
2. Check failure paths, boundaries, concurrency, resource lifetime, security and test coverage where applicable.
3. Prioritize material defects. Each finding should include severity, path/symbol, evidence, impact and actionable remediation.
4. State review scope and unverified claims. Do not edit unless asked. If no material findings, say so.
