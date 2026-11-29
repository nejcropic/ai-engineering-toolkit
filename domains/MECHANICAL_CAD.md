# Mechanical CAD — candidate project rules

- Define design intent, reference datums, units, tolerances, interfaces and operating environment.
- Prefer named parameters and simple constrained, editable feature history; avoid fragile topology references when better references exist.
- Preserve mating interfaces and unrelated geometry. Re-check references after feature changes.
- Verify dimensions, closed bodies, volume, hole positions, clearance and interference as applicable; distinguish geometry from structural/thermal analysis.
- Check meaningful parameter variants and assembly motion. Specify manufacturing process, minimum features and tolerance assumptions when known; do not invent material data.
- Preserve original designs and revision history. Obtain authorization before file replacement, export or manufacturing operations.
- For SolidCraft, use relevant native skills and targeted command discovery. See the [optional integration](../integrations/solidcraft/README.md); these rules also apply to other CAD environments.
