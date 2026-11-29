# Prompt — audit Claude Code environment (read-only)

Scope: [user-level / this project / both]. Audit only accessible, authorized configuration. Use one agent; do not change files or settings.

- Identify installed client/version, active configuration scopes, overrides and managed restrictions. Inspect Configured Claude home (usually `~/.claude`), user/project `CLAUDE.md`, applicable nested files and `.claude/rules/`, settings and local overrides, agents, skills and commands.
- Inventory enabled plugins, skills, agents, hooks, MCP servers and available tool surfaces using supported client features where possible. Record configuration versus observed activation separately.
- Identify conflicting rules, redundant startup context, oversized descriptions, mandatory workflows, duplicate agents and risky permissions. Check model defaults, effort, delegation limits and fallback behavior against current docs.
- Use actual usage/context telemetry if available; otherwise mark overhead estimates as unmeasured. Do not read authentication stores, dump environment variables, disclose secrets, launch servers, or contact third-party endpoints solely for the audit. Redact credentials and sensitive paths.
- Report prioritized findings with evidence, proposed minimal change, trade-off and rollback; distinguish unavailable or inaccessible settings from verified facts. Do not apply changes.

References: https://code.claude.com/docs/en/settings ; https://code.claude.com/docs/en/costs ; https://code.claude.com/docs/en/troubleshooting
