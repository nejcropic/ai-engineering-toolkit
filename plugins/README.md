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

CLI builds that expose `codex plugin add` can install `aet@aet-toolkit` and optionally `aet-engineering@aet-toolkit`. Use `codex plugin list --marketplace aet-toolkit` to inspect their state and `codex plugin remove <name>@aet-toolkit` to uninstall. Check your build's help and the [tested CLI version](../benchmarks/EVIDENCE.md). [OpenAI CLI reference](https://developers.openai.com/codex/cli/reference)

With an npm-installed CLI on Windows PowerShell, use `codex.cmd` if the PowerShell execution policy blocks `codex.ps1`. Open a fresh session after installation and select the discovered skill from the picker. Codex CLI 0.172.0 listed `aet:aet-debugging`, `aet:aet-project-onboarding` and `aet-engineering:aet-performance` for plugins. Manual installs used unqualified names. The current OpenAI plugin guide lists the desktop app and CLI as supported Codex surfaces. For an IDE extension, use [manual skills](../docs/INSTALLATION.md) where supported. [OpenAI plugin guide](https://learn.chatgpt.com/docs/plugins) · [OpenAI skill guide](https://developers.openai.com/codex/skills)

Use `codex plugin marketplace upgrade aet-toolkit` to refresh a Git-backed catalog, then update the installed plugin through the host. On the CLI build in the evidence report, running `codex plugin add` again against a local directory catalog picked up a newer package version. Uninstall each plugin before removing its catalog with `codex plugin marketplace remove aet-toolkit`. Use the manual integration if your client offers no plugin manager.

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
