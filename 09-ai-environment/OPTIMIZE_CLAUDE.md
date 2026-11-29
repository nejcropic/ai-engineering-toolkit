# Prompt — apply approved Claude Code optimizations

Approved audit findings and scope: [paste selected findings]. Use one agent. Verify current settings and official version-specific configuration before editing.

- Apply only approved changes; preserve unrelated entries, managed policies, user preferences and security restrictions. Inspect the diff and retain a recoverable previous version without exporting secrets.
- Reduce duplicated instructions, unnecessary startup context or explicitly approved redundant workflows. Prefer minimal changes. Never bypass approvals, relax sandboxing, disable safety controls or expose credentials.
- Do not install/uninstall plugins, change permissions, modify MCP configuration, switch billing or alter global settings unless separately authorized in scope.
- Validate syntax and discovery with supported, non-destructive checks; distinguish static validation from runtime verification. Do not launch external services or hardware.
- Report exact changed files/settings, expected (not guaranteed) savings, verification and rollback steps. Recommend a comparable usage experiment.

References: https://code.claude.com/docs/en/settings ; https://code.claude.com/docs/en/costs ; https://code.claude.com/docs/en/troubleshooting
