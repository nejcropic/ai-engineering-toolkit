# Quick start

Use this toolkit with Codex or Claude Code. For SolidCraft CAD, use the separate [SolidCraft setup](integrations/solidcraft/README.md) and [CAD startup prompt](prompts/start-here/START_SOLIDCRAFT_PROJECT.md); do not install coding-agent files into the CAD app. Plugins are optional and no runtime dependencies or account changes are required. The examples assume a local checkout or extracted ZIP.

For optional task-level workflow selection, see [profiles](core/profiles/README.md) and the [adaptive task prompt](prompts/start-here/START_ADAPTIVE_TASK.md). Do not load the entire toolkit.

## Recommended: native plugin

Follow the [native plugin quick start](plugins/README.md) for your client. Start with `aet` and use the `aet-project-onboarding` skill in the target project. Add `aet-engineering` only if needed. Global rules, agents and domain templates remain opt-in; avoid installing duplicate manual skills. The rest of this guide is the manual setup path.

## 1. Install global instructions (once, optional)

Choose your client:

| Client | Source | Destination |
|---|---|---|
| Codex | [AGENTS.md](integrations/codex/AGENTS.md) | `~/.codex/AGENTS.md` (or configured Codex home) |
| Claude Code | [CLAUDE.md](integrations/claude-code/CLAUDE.md) | `~/.claude/CLAUDE.md` |

Create the destination directory if needed. If the destination file already exists, back it up and merge the rules, resolving duplicates and conflicts. Do not overwrite it blindly. The `~` notation means the user's home directory, normally `%USERPROFILE%` on Windows. Restart or open a fresh session and verify that the client discovers the intended file. The [personal chat instructions](core/instructions/PERSONAL_INSTRUCTIONS.md) are optional and belong in account preferences, not your repository.

## 2. Set up a project

Open the target project in the coding client, not the toolkit directory. Pick exactly one prompt from [prompts/start-here](prompts/start-here/README.md):

- [New project](prompts/start-here/START_NEW_PROJECT.md): start from a specification or an empty repository.
- [Existing project](prompts/start-here/START_EXISTING_PROJECT.md): introduce project instructions into an established codebase.
- [Optimize project](prompts/start-here/START_OPTIMIZE_PROJECT.md): consolidate existing AI rules and workflows.
- [Embedded](prompts/start-here/START_EMBEDDED_PROJECT.md), [Python GUI](prompts/start-here/START_PYTHON_GUI_PROJECT.md) or [measurement/control](prompts/start-here/START_MEASUREMENT_CONTROL_PROJECT.md): use one as a domain-specific entry point, not in addition to the generic prompt.

Fill in the absolute toolkit path, target client and relevant project details. Paste the prompt into a fresh session. Use a balanced model for setup; start without subagents. If the client cannot read the toolkit location, attach the referenced files or grant narrowly scoped read access using the normal client controls. Do not relax security settings.

Review the resulting instruction files and diff. For an existing project, ensure application code, tests, settings and user changes were preserved. Verify that the actual client loads the intended project and nested rules. If you use both clients, check each separately. Commit the approved project instructions to your project repository when appropriate.

## 3. Do the first task

A normal concise prompt is enough for simple work:

> Fix the empty-input crash in the CSV parser. Preserve the public API and existing valid-input behavior. Run the affected tests and report the result.

For a larger task, use [TASK.md](templates/TASK.md) or one [specialized prompt](prompts/development). Fill in the objective, scope, constraints and acceptance criteria. Do not paste the entire toolkit into the conversation. Use a fresh session for unrelated work and [HANDOFF.md](templates/HANDOFF.md) when continuity is needed.

## 4. Add advanced components only when useful

- [Skills](skills/README.md): install individual directories into your client's global or project skill location. Try debugging or performance first. Verify discovery, then invoke the skill with a concrete task instead of also pasting the matching prompt.
- [Agents](agents/README.md): copy selected native definitions and verify supported model IDs. Try a tester or explorer for a bounded independent task. No delegation is necessary for routine single-agent work.
- [Domain templates](domains/README.md): give relevant templates to the setup agent; do not install all as permanent instructions.
- [Environment audits](prompts/auditing/README.md): audit first, approve specific changes separately. Never grant broad permissions just to run the audit.

Example: in a Python/Qt project, use the Python GUI startup prompt; review the generated project rules; install only a performance skill if profiling is a recurring need. For an STM32 project, use the embedded startup prompt and keep physical hardware operations explicitly authorized.

## 5. Verify whether the setup helps

Run the [benchmark protocol](BENCHMARKS.md) using a baseline and one candidate workflow. Record total usage including worker calls, successful task completion, elapsed time and rework. Do not assume that a shorter prompt or cheaper model reduces total cost. Keep the simpler workflow if quality-adjusted usage does not improve.

## Troubleshooting

- Instructions not loaded: check the client version, actual configuration home, working directory and instruction discovery. Open a fresh session.
- Skill/agent not found: check the native installation path and definition syntax; verify model access. Use the normal prompt instead if unavailable.
- Instructions conflict: resolve duplicates explicitly; retain project safety and behavior requirements. Do not assume identical precedence across clients.
- Usage increased: remove unnecessary automatic skills/delegation, bound tool output, avoid unrelated scans and compare again.

See [README](README.md) for the full library. Native plugin installation and the optional [manual component manager](docs/INSTALLATION.md) are available.
