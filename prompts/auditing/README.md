# AI environment audit and optimization

For SolidCraft, use [audit](AUDIT_SOLIDCRAFT.md) then [approved optimization](OPTIMIZE_SOLIDCRAFT.md). Use the matching `AUDIT_*.md` first; review findings and select changes. Then pass only approved findings to the matching `OPTIMIZE_*.md`. These are environment-level prompts, unlike the repository instruction audit in `prompts/project-setup/`. Some clients cannot access user-level settings or usage metrics; do not bypass access boundaries. No automatic cleanup or permission changes.

For overlapping instructions, skills and plugins, use the read-only [conflict audit](AUDIT_CONFLICTS.md).
