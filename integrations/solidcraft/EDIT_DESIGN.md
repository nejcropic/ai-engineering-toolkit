# Edit an existing CAD design

Target: [design/body/feature, attach selection if available]
Requested change: [specific dimensions or behavior]
Invariants: [interfaces, datums, holes, other components, tolerances]
Acceptance checks: [before/after measurements and parameter variants]

Inspect relevant existing parameters/features first and use the native editing skill. Prefer changing the existing parametric definition rather than rebuilding unrelated geometry. Dry-run risky edits when supported; verify the resulting state, then apply only the requested change. Check dimensions, topology/feature errors and preserved interfaces. Re-resolve references after topology changes. Do not save/export/overwrite unless authorized. Report actual measured results and limitations.
