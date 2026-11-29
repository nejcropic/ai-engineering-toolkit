# Prompt — review changes (read-only)

Review target: [diff, revision or specific files]
Priorities: [correctness, regressions, safety, concurrency, performance as relevant]

Inspect the diff and direct dependencies. Check behavioral contracts, boundary conditions, error paths and relevant tests. Report concrete findings ordered by severity, with file/line references, impact and a practical fix. Separate confirmed defects from concerns requiring evidence. Avoid stylistic noise. Do not edit files unless asked; state verification limits.
