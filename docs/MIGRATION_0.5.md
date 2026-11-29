# Migrate from 0.4.x to 0.5

The repository paths changed. Native installed destination paths and skill/agent names did not. Existing user configurations are not modified. Back up installed files; merge updated rules only if desired. Update custom scripts, bookmarks and startup prompts referencing the old source paths. Do not copy the whole toolkit into a project.

| Old source | New source |
|---|---|
| `01-global/AGENTS.md` | `integrations/codex/AGENTS.md` |
| `01-global/CLAUDE.md` | `integrations/claude-code/CLAUDE.md` |
| `01-global/SOLIDCRAFT.md` | `integrations/solidcraft/INSTRUCTIONS.md` |
| `01-global/PERSONAL_INSTRUCTIONS.md` | `core/instructions/PERSONAL_INSTRUCTIONS.md` |
| `02-project-setup/` | `prompts/project-setup/` |
| `03-templates/` | `templates/` |
| `04-prompts/` | `prompts/development/` |
| `05-guides/` | `docs/guides/` |
| `06-agents/codex/` | `integrations/codex/agents/` |
| `06-agents/claude/` | `integrations/claude-code/agents/` |
| `06-agents/README.md` | `agents/README.md` |
| `07-skills/` | `skills/` |
| `08-engineering-domains/` | `domains/` |
| `09-ai-environment/` | `prompts/auditing/` |
| `10-start-here/` | `prompts/start-here/` |
| `11-benchmarks/` | `benchmarks/` |
| `12-solidcraft/` | `integrations/solidcraft/` |

0.4.1 SolidCraft files are included. If updating from 0.4.0, no separate 0.4.1 step is needed when using the full 0.5 distribution. Keep historical benchmark results with their original revision and paths. Run offline checks and recheck actual native discovery after updating. See [quick start](../QUICKSTART.md).
