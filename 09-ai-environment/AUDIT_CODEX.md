# Prompt — audit Codex environment (read-only)

Scope: [user-level / this project / both]. Audit only accessible, authorized configuration. Use one agent; do not change files or settings.

- Identify installed client/version, active configuration scopes, overrides and managed restrictions. Inspect Configured Codex home (usually `~/.codex`), root and applicable nested `AGENTS.md`/overrides, `config.toml`, project `.codex/`, user and project `.agents/skills/`.
- Inventory enabled plugins, skills, agents, hooks, MCP servers and available tool surfaces using supported client features where possible. Record configuration versus observed activation separately.
- Identify conflicting rules, redundant startup context, oversized descriptions, mandatory workflows, duplicate agents and risky permissions. Check model defaults, effort, delegation limits and fallback behavior against current docs.
- Use actual usage/context telemetry if available; otherwise mark overhead estimates as unmeasured. Do not read authentication stores, dump environment variables, disclose secrets, launch servers, or contact third-party endpoints solely for the audit. Redact credentials and sensitive paths.
- Report prioritized findings with evidence, proposed minimal change, trade-off and rollback; distinguish unavailable or inaccessible settings from verified facts. Do not apply changes.

References: https://developers.openai.com/codex/subagents ; https://developers.openai.com/codex/skills
