# AI Engineering Toolkit — v0.7.0 (release candidate)

**Better engineering. Less context. More value per token.**

A reusable library for Codex and Claude Code, with optional SolidCraft CAD integration, covering software, embedded systems, controls, measurement, mechanical design and technical research. Keep this toolkit outside normal project context. Use individual prompts only when needed.

**Start here:** [Quick start](QUICKSTART.md) · [Startup prompts](prompts/start-here/README.md) · [Benchmarks](BENCHMARKS.md) · [Compatibility](COMPATIBILITY.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

Optional: [Adaptive workflows and profiles](core/profiles/README.md) · [Offline routing adviser](scripts/ROUTING.md). No runtime model switching.

## Install once

**Recommended:** install the [native plugin](plugins/README.md) for Claude Code or Codex; add the advanced bundle only when needed. No Python is required for native plugins. Global rules and agents remain separately opt-in. The [manual component manager](docs/INSTALLATION.md) supports dry-run, managed updates and uninstall. For manual global instructions:
- Codex: merge `integrations/codex/AGENTS.md` into `~/.codex/AGENTS.md` (or the configured Codex home).
- Claude Code: merge `integrations/claude-code/CLAUDE.md` into `~/.claude/CLAUDE.md`.
- On Windows, `~` is your user home (typically `%USERPROFILE%`). Create directories as needed. Back up existing files; do not overwrite existing rules blindly.
- The optional personal instructions are for ordinary chat account preferences, not project files.

For CAD modeling, see the [SolidCraft quick start and integration](integrations/solidcraft/README.md). In-app users paste concise CAD instructions instead of installing coding-agent files.

## Per project
| Situation | Use |
|---|---|
| New repository | [New project](prompts/project-setup/NEW_PROJECT.md) |
| Existing repository, little AI setup | [Existing project](prompts/project-setup/EXISTING_PROJECT.md) |
| Existing instructions, excessive context or overhead | [Optimize setup](prompts/project-setup/OPTIMIZE_AI_SETUP.md) |
| Check setup without edits | [Audit setup](prompts/project-setup/AUDIT_AI_SETUP.md) |

Paste the selected prompt in the coding agent with the repository open, or use a ready-to-paste entry point in `prompts/start-here/`. Specify Codex, Claude Code, or both. Run one setup prompt, not all four. Review the diff. Confirm instruction discovery with the actual installed client. Project instructions should contain project-specific constraints, not copies of global rules. For both tools, prefer one shared canonical file when supported; otherwise use a supported import or scoped adapter, and verify nested discovery. For Claude-only projects use CLAUDE.md; Codex-only use AGENTS.md.

## Daily work
Use a short normal prompt for simple tasks; use `templates/TASK.md` or a relevant `prompts/development/` file for complex tasks. Only create plans or handoffs when the task justifies them. Use the guides as references, not mandatory reads for agents.

## Important
Instruction files influence behavior, not enforce model routing, permissions or hard budgets. Configure those natively where supported. Do not install plugins or enable unrestricted permissions automatically. Compare actual usage and verified task outcomes before adding more automation.

References: https://developers.openai.com/codex/guides/agents-md ; https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra ; https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/costs ; https://code.claude.com/docs/en/sub-agents

## Architecture

See [repository architecture](docs/ARCHITECTURE.md) and [migration from 0.4.x](docs/MIGRATION_0.5.md). Shared instructions and roles live in `core/` and `agents/`; copy-ready client files live in `integrations/`. No installer required.

## Optional advanced modules

| Directory | Purpose | Installation |
|---|---|---|
| `agents/` | Five canonical roles | Copy native definitions from `integrations/`; verify model access |
| `integrations/` | Client adapters and optional plugin guides | See [integrations](integrations/README.md) |
| `skills/` | Ten portable on-demand workflows | Install a native bundle or copy selected skill directories |
| `domains/` | Nine domain rule templates | Supply relevant templates to setup prompts, not wholesale |
| `prompts/auditing/` | Client-specific read-only audit and approved optimization | Paste matching prompt; no automatic changes |
| `prompts/start-here/` | Ready-to-use entry points | Fill placeholders and paste |
| `integrations/solidcraft/` | Optional CAD integration and manual benchmark | Follow [SolidCraft setup](integrations/solidcraft/README.md) only if needed |

Start with global rules and one project setup prompt. Add optional agents and skills only for recurring needs; their discovery metadata and execution still have costs. See each directory README for installation, scope and caveats. The toolkit contains no credentials, executable hooks, install scripts or mandatory external services.

## Public repository

Keep this toolkit in its own Git repository. Users can install native plugins from the repository marketplace, or clone/download it and install selected files manually. `CONTRIBUTING.md` describes maintenance expectations. The toolkit is released under the [MIT License](LICENSE). Model availability and client discovery vary. See the [compatibility matrix](COMPATIBILITY.md) for static validation scope and the live-test procedure. Native client discovery and model access are not verified. No token-savings guarantees.

Additional references (checked November 2026): https://developers.openai.com/codex/subagents ; https://developers.openai.com/codex/skills ; https://code.claude.com/docs/en/skills ; https://code.claude.com/docs/en/settings

## Benchmarking

[Reproducible protocol](BENCHMARKS.md) and [reference workload](benchmarks/README.md): six fixed tasks (three small and three multi-file), independent Python acceptance evaluator and a CSV results template. No live AI benchmark results yet. Native plugin distribution and an optional manual component manager are available; live benchmarks remain deferred.

## Development and validation

Normal toolkit use needs no Python dependencies. For development, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run these commands from the repository root. The lockfile supplies the development dependencies for the local `.venv`.

```sh
uv sync --group dev
uv run --no-sync python -B scripts/render_integrations.py --check
uv run --no-sync python -B scripts/build_plugins.py --check
uv run --no-sync python -B scripts/validate.py
uv run --no-sync python -B -m pytest tests -v
```

On Windows, [validate.bat](validate.bat) syncs the development environment and runs the validator and tests. [Contributing](CONTRIBUTING.md) describes the full checks, including the adapter drift check. CI runs those checks on Linux and Windows without calling live AI clients.
