# Client-aware workflow routing

The profiles use provider-neutral tiers. Native configuration and model access remain under user control. [Model examples](models.json) are v0.5 role examples, not a live model catalog. Verify availability, permissions, plan and client version before using them.

| Client | Main model selection | Optional delegation |
|---|---|---|
| Codex | Select an available model and reasoning effort using the installed client's controls; request a switch if needed | Use installed native TOML roles only if discoverable and supported |
| Claude Code | Select an available tier through native controls; Haiku / Sonnet / Opus are illustrative fast / balanced / strong mappings | Use installed Markdown roles with verified tool/model access |
| SolidCraft in-app | Use app-provided choices if exposed; otherwise report model control unavailable | Do not assume native coding subagents; single assistant |
| SolidCraft external MCP | Use the host coding client's confirmed controls; CAD tools retain separate permissions | Follow the host rules; do not assume workers share CAD session or write access |

The [capability manifest](capabilities.json) describes documented expectations, not a runtime probe. Do not infer model/agent availability from the manifest alone. Unknown support means no delegation. Profile use never edits global settings, installs plugins, changes permissions or invokes CAD/hardware tools. If Superpowers or Ponytail is already active, retain one workflow owner and resolve rule conflicts using the [audit](../prompts/auditing/AUDIT_CONFLICTS.md).
