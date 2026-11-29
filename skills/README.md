# Portable skills (optional)

Prefer the [native plugin bundles](../plugins/README.md) for convenience, or install selected skills manually. Do not install the same skill via both paths. The adaptive task and audit skills are standalone counterparts of the core workflow and audit prompts.

Each `aet-*` directory is a self-contained skill with standard `name` and `description` frontmatter. Copy individual folders into `~/.agents/skills/` (Codex) or `~/.claude/skills/` (Claude Code), or the corresponding `.agents/skills/` / `.claude/skills/` in a project. Do not copy this README as a skill. Confirm discovery in your installed client; Codex supports explicit skill selection (e.g. `$aet-debugging` where available); Claude supports `/aet-debugging`. Natural-language invocation is also possible. Portable skills allow automatic selection where supported. If you want Claude manual-only invocation, add `disable-model-invocation: true` to your installed copy's frontmatter.

Install a few useful skills initially; descriptions still consume context. Do not load full skill content at every startup or preload all skills into all agents. Keep device-specific details in project docs or local skills. No executable scripts, hooks, required MCP services or pre-approved tools are included.

The optional [aet-cad-design](aet-cad-design/SKILL.md) skill is for external coding agents with CAD tools; the SolidCraft in-app Assistant uses its native references and pasted prompts instead. See [SolidCraft integration](../integrations/solidcraft/README.md).

For a simple bug fix use a short prompt instead. Evaluate skill use on representative tasks and remove redundant skills. If maintaining both the prompt library and skills, update corresponding workflows together; they are standalone alternatives, not meant to be loaded simultaneously.

Docs: https://developers.openai.com/codex/skills ; https://code.claude.com/docs/en/skills
