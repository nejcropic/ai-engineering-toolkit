# Native plugins (v0.7)

Plugin installation is the convenient distribution option; the portable toolkit and manual integration remain supported. Install **aet** for core workflows. Add **aet-engineering** only for recurring performance, refactoring, hardware or CAD tasks. The two bundles have disjoint skill names. Neither automatically installs global instructions, agents, hooks, MCP servers or permission changes. Native discovery and model entitlement must be verified in your client.

## Claude Code

In Claude Code, add the repository marketplace, then install the core plugin:

```text
/plugin marketplace add nejcropic/ai-engineering-toolkit
/plugin install aet@aet-toolkit
```

Optional: `/plugin install aet-engineering@aet-toolkit`. Select user/project scope as appropriate. After installation, use a fresh session or the client's reload command. Invoke `/aet:aet-debugging` or `/aet:aet-project-onboarding` with your task. Optional bundle example: `/aet-engineering:aet-performance`. Check the actual commands listed by your client. For local testing without publishing, run `claude --plugin-dir ./plugins/claude-code/aet` from the toolkit root.

Use the client's `/plugin` manager to inspect, update (including refreshing the marketplace), disable or uninstall. Do not edit cached plugin files. For a reproducible setup, use a reviewed release tag/ref when available. The marketplace follows the default branch unless pinned.

## Codex

In a shell, register the repository marketplace:

```sh
codex plugin marketplace add nejcropic/ai-engineering-toolkit
codex plugin marketplace list
```

In the Codex/ChatGPT desktop app, open Plugins, select AI Engineering Toolkit (marketplace `aet-toolkit`), and install `aet`. Add `aet-engineering` only when useful. Restart/refresh as documented by your client. A local checkout can be registered with `codex plugin marketplace add /absolute/path/to/ai-engineering-toolkit` instead. Do not register both sources under the same name. Repository-local discovery may also expose the catalog while the toolkit repo is open.

Use `$aet-debugging`, `$aet-project-onboarding`, or select the discovered skill in the client. Names may be qualified by the host; verify the exact invocation in the skill picker. Use `codex plugin marketplace upgrade aet-toolkit` to refresh a tracked catalog, then update the installed plugin through the host; use the host plugin manager to disable/uninstall. Removing a marketplace (`codex plugin marketplace remove aet-toolkit`) is not a substitute for uninstalling a plugin. Do not assume a CLI-only client can install every catalog plugin; use the manual integration if the plugin manager is unavailable.

## What to use

| Task | Skill |
|---|---|
| Project setup or optimization | `aet-project-onboarding` |
| Read-only configuration or overlap audit | `aet-audit` |
| Complex work with a selected profile | `aet-adaptive-task` |
| Root-cause investigation | `aet-debugging` |
| Bounded review | `aet-code-review` |
| Session continuation | `aet-handoff` |
| Optional advanced workflows | `aet-performance`, `aet-refactoring`, `aet-hardware-debugging`, `aet-cad-design` |

Use normal concise prompts for simple work. Install or merge the [global rules](../core/instructions/ENGINEERING.md) separately only if you want persistent guidance. Plugin installation does not replace project `AGENTS.md`/`CLAUDE.md` or guarantee invocation. Choose one of Minimal, Economy, Balanced or Quality in `aet-adaptive-task`; these are per-task advisory profiles, not runtime model/budget settings. Domain templates and native agent definitions remain opt-in manual components; no unsupported Codex plugin agent packaging is assumed. See [profiles](../core/profiles/README.md), [agents](../agents/README.md), and the [manual component manager](../docs/INSTALLATION.md).

## Migrating a manual setup

Run `aet-audit` or the [read-only conflict audit prompt](../prompts/auditing/AUDIT_CONFLICTS.md) before changes. Review active skill/agent names, global/project rules and any Superpowers/Ponytail overlap. Back up and remove only duplicate manual skills after confirming plugin discovery. Keep project-specific instructions, unrelated skills, existing permission policies and selected agents. Choose one workflow owner where tools overlap. Uninstalling the plugin will not remove manually installed files. The audit is advisory and cannot detect every semantic conflict or inaccessible configuration.

## Maintainers

Run `python scripts/build_plugins.py` from the repository root after editing canonical skills or the package version. Commit generated packages and both marketplace manifests. `python scripts/build_plugins.py --check` is read-only and detects missing, modified and unexpected files. Do not edit generated packages directly. The v0.7 builder intentionally supports self-contained single-file skills; it fails on extra skill resources rather than silently omitting them. No external runtime service is included. Native smoke tests and token benchmarks are still required; see [compatibility](../COMPATIBILITY.md).

Official references: [Claude marketplaces](https://code.claude.com/docs/en/plugin-marketplaces), [Claude manifest](https://code.claude.com/docs/en/plugins-reference), [OpenAI packaging and marketplaces](https://developers.openai.com/plugins/build/plugins).
