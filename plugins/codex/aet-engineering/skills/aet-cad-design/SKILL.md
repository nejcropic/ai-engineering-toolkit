---
name: aet-cad-design
description: "Plan, modify or verify parametric mechanical CAD geometry against explicit engineering requirements using available CAD tools."
---

# Mechanical CAD design and verification

Optional external-agent skill. Use only for relevant CAD tasks; do not assume an in-app Assistant discovers local skills. Respect project rules and permissions.

1. Identify the intended document, units, datums, interfaces, constraints and acceptance checks. Inspect only relevant geometry. Confirm authorization for edits.
2. Plan a minimal parametric feature sequence or targeted edit. Calculate expected dimensions and volumes independently where useful. For SolidCraft, load the applicable native skill reference and discover only needed commands; avoid duplicating native workflows.
3. Use bounded edits with rollback/dry-run where supported and appropriate. Do not parallelize writes to the same design. Confirm actual state after failures before retrying.
4. Verify numerical geometry, feature errors and relevant parameter variants or assembly clearances. Use visual checks only as complementary evidence. Confirm restoration after temporary checks.
5. Report measured outcomes, unmet requirements and limitations. No unauthorized saves, exports, manufacturing or claims of structural safety.
