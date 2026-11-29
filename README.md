## AI Engineering Toolkit — draft v0.3

### Better engineering. Less context. More value per token.

A reusable library for Codex and Claude Code, covering software, embedded systems, controls, measurement and technical research. Keep this toolkit outside normal project context. Use individual prompts only when needed.

**Start here:** [Quick start](QUICKSTART.md) · [Benchmark protocol](BENCHMARKS.md)

## Install once

- Codex: merge `01-global/AGENTS.md` into `~/.codex/AGENTS.md` (or the configured Codex home).
- Claude Code: merge `01-global/CLAUDE.md` into `~/.claude/CLAUDE.md`.
- On Windows, `~` is your user home (typically `%USERPROFILE%`). Create directories as needed. Back up existing files; do not overwrite existing rules blindly.
- The optional personal instructions are for ordinary chat account preferences, not project files.

## Per project

| Situation                                            | Use                                     |
| ---------------------------------------------------- | --------------------------------------- |
| New repository                                       | `02-project-setup/NEW_PROJECT.md`       |
| Existing repository, little AI setup                 | `02-project-setup/EXISTING_PROJECT.md`  |
| Existing instructions, excessive context or overhead | `02-project-setup/OPTIMIZE_AI_SETUP.md` |
| Check setup without edits                            | `02-project-setup/AUDIT_AI_SETUP.md`    |

Paste the selected prompt in the coding agent with the repository open, or use a ready-to-paste entry point in `10-start-here/`. Specify Codex, Claude Code, or both. Run one setup prompt, not all four. Review the diff. Confirm instruction discovery with the actual installed client. Project instructions should contain project-specific constraints, not copies of global rules. For both tools, prefer one shared canonical file when supported; otherwise use a supported import or scoped adapter, and verify nested discovery. For Claude-only projects use CLAUDE.md; Codex-only use AGENTS.md.

## Daily work

Use a short normal prompt for simple tasks; use `03-templates/TASK.md` or a relevant `04-prompts/` file for complex tasks. Only create plans or handoffs when the task justifies them. Use the guides as references, not mandatory reads for agents.

## Important

Instruction files influence behavior, not enforce model routing, permissions or hard budgets. Configure those natively where supported. Do not install plugins or enable unrestricted permissions automatically. Compare actual usage and verified task outcomes before adding more automation.

References: https://developers.openai.com/codex/guides/agents-md ; https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra ; https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/costs ; https://code.claude.com/docs/en/sub-agents

## Optional advanced modules

| Directory                 | Purpose                                                   | Installation                                                   |
| ------------------------- | --------------------------------------------------------- | -------------------------------------------------------------- |
| `06-agents/`              | Five role profiles per client                             | Copy only selected definitions; verify model access            |
| `07-skills/`              | Seven portable on-demand workflows                        | Copy selected skill directories to the client's skill location |
| `08-engineering-domains/` | Eight domain rule templates                               | Supply relevant templates to setup prompts, not wholesale      |
| `09-ai-environment/`      | Client-specific read-only audit and approved optimization | Paste matching prompt; no automatic changes                    |
| `10-start-here/`          | Ready-to-use entry points                                 | Fill placeholders and paste                                    |

Start with global rules and one project setup prompt. Add optional agents and skills only for recurring needs; their discovery metadata and execution still have costs. See each directory README for installation, scope and caveats. The toolkit contains no credentials, executable hooks, install scripts or mandatory external services.

## Public repository

Keep this toolkit in its own Git repository. Users can clone or download it and install selected files manually. `CONTRIBUTING.md` describes maintenance expectations. A license has intentionally not been chosen on the maintainer's behalf; choose one before public release. Model availability and client discovery vary. Configuration syntax was checked against official documentation and statically validated, not exercised in live client sessions. No token-savings guarantees.

Additional references (checked November 2026): https://developers.openai.com/codex/subagents ; https://developers.openai.com/codex/skills ; https://code.claude.com/docs/en/skills ; https://code.claude.com/docs/en/settings

## Benchmarking

[Reproducible protocol](BENCHMARKS.md) and [reference workload](11-benchmarks/README.md): fixed tasks, independent Python acceptance evaluator and a CSV results template. No live AI benchmark results yet. Manual installation only; an optional installer is deferred.
