# Optional agents

Native plugin bundles do not install these agents automatically. Use the [manual component manager](../docs/INSTALLATION.md) or select native definitions manually after checking model and tool access.

Install only roles that solve a repeated problem. Each invocation consumes its own context; do not automatically run every role. Built-in agents may already suffice. Names use `aet-` to reduce collisions.

| Role | Codex example | Claude example | Scope |
|---|---|---|---|
| explorer | Luna | Haiku | Read-only investigation |
| implementer | Luna | Haiku | Routine bounded edits |
| tester | Luna | Haiku | Tests only |
| reviewer | Sol | Sonnet | Read-only review |
| architect | Astra | Opus | Read-only design |

Copy selected `.toml` files from `integrations/codex/agents/` to `~/.codex/agents/` or project `.codex/agents/`. Copy selected `.md` files from `integrations/claude-code/agents/` to `~/.claude/agents/` or project `.claude/agents/`. Honor custom configuration homes and managed settings. Review collisions before copying. Restart or refresh discovery as required. Ask the main agent to use `aet-explorer` for a specific bounded question. Verify the actual model and tool access in the client. Model IDs and effort support depend on the client, plan and version; change to an available model if necessary. Haiku definitions deliberately omit effort overrides for portability.

Claude read-only agents have a restricted tool list (no shell or edits). Codex read-only behavior is an instruction, not a sandbox guarantee; configure parent permissions appropriately. Worker instructions are not security boundaries. No permission or MCP changes are installed. For a review of uncommitted diffs, pass the bounded diff from the parent if the reviewer has no shell. Prefer main-agent testing when no isolation benefit exists.

Docs: https://developers.openai.com/codex/subagents ; https://code.claude.com/docs/en/sub-agents

## Source and generated adapters

Canonical bodies live in [roles](roles/). Native files: [Codex](../integrations/codex/agents/), [Claude Code](../integrations/claude-code/agents/). Do not install canonical role bodies directly. Model and tool metadata live in [models.json](../integrations/models.json). See [integration maintenance](../integrations/README.md).
