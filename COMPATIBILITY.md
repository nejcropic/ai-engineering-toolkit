# Compatibility

Static validation checks repository structure. The v0.8 checks exercised native plugin lifecycle and context discovery in the standalone Codex CLI and the binaries bundled with Desktop and VS Code. A follow-up authenticated CLI turn read and used a skill from each AET bundle. Desktop host UI lifecycle, Claude Code and SolidCraft behavior remain unverified. The current OpenAI plugin guide lists the CLI and Desktop as supported Codex plugin surfaces. [Initial evidence](benchmarks/EVIDENCE.md) · [Real-world validation](benchmarks/REAL_WORLD_VALIDATION.md) · [OpenAI plugin guide](https://learn.chatgpt.com/docs/plugins)

| Component | Configuration | Static check | Live client/version |
|---|---|---|---|
| Codex instructions | `AGENTS.md`, including nested project rules | Files/links | Not tested |
| Claude Code instructions | `CLAUDE.md`; repository maintenance imports `AGENTS.md` | Files/links | Not tested |
| Codex agents | `.toml`: name, description, model, model_reasoning_effort, developer_instructions | TOML and required fields | Not tested |
| Claude Code agents | `.md`: YAML frontmatter, model aliases, tools, optional effort | YAML and required fields | Not tested |
| Codex skills | `SKILL.md`, `name` and `description` | YAML and folder/name matching | Not tested |
| Claude Code skills | Same portable definitions | YAML and folder/name matching | Not tested |
| SolidCraft Assistant | Custom instruction text (4000-character cap), native skills via app tools | Required files, text length | Not tested |
| SolidCraft external MCP | Native client MCP setup; optional CAD skill | Links and skill frontmatter; MCP connection not tested | Not tested |
| Claude Code plugin | `.claude-plugin/plugin.json` and repository marketplace; skills only | Generated package consistency; not vendor parser validation | Not tested |
| Codex plugin | Portable `plugin.json`, `.codex-plugin/plugin.json` compatibility fallback and `.agents/plugins/marketplace.json`; skills only | Generated package consistency | CLIs `0.172.0` and `0.171.0-alpha.13.2` passed local catalog, install, context discovery, both local updates and uninstall. Standalone CLI `0.172.0` passed explicit authenticated skill use from both bundles. |
| Manual component manager | Python 3.11+; explicit destination and opt-in apply | Filesystem regression tests; native discovery not covered | Not tested in client |
| Benchmark evaluator | Python 3.11+; stdlib only | Regression tests in CI | Not an AI client |

The optional Codex agent files ship example model IDs `gpt-6-luna`, `gpt-6.2-sol` and `gpt-6.2-astra`; Claude examples use `haiku`, `sonnet` and `opus`. Availability and accepted effort values depend on your installed client and account. Replace unsupported values in your installed copies with a model/effort available in your client; do not silently assume fallback. Read-only role instructions are not a security boundary.

## Live smoke-test checklist

Use a temporary repository and test only selected components. Keep normal permission policies. Record client/version, platform, model actually used, effort, discovery paths, date, and result/error. Do not upload secrets or private logs.

1. Record `codex --version` or `claude --version` as appropriate. Install one global or project instruction file; verify discovery in a fresh session (Claude `/memory` where supported). Test a harmless project-specific convention, including a nested rule if relevant.
2. Install one explorer agent from [agents](agents/README.md). Ask the primary agent to locate one symbol using that named role. Verify role discovery and the model actually selected from client evidence. Confirm no writes occurred. Test a tester/implementer separately if using them.
3. Install one skill from [skills](skills/README.md); invoke it explicitly on a small synthetic task. Verify discovery and workflow execution, not just the model's claim that it loaded the skill.
4. Record pass, fail or unavailable for each component. Report unexpected fallback and unsupported effort/model fields. Run usage comparisons separately using [BENCHMARKS.md](BENCHMARKS.md).

For SolidCraft, use a disposable blank design. Record the app/CLI build (`version` tool), session mode and actual model. Check custom instructions on a fresh chat, relevant native skill access and a harmless design/measurement task. Verify numerical geometry independently, then record pass/fail/unavailable. Test external MCP separately from the in-app Assistant. See the [CAD integration](integrations/solidcraft/README.md).

Use this table in a report or contribution:

| Date | Client/version | OS | Component | Requested model/effort | Observed model/effort | Result | Evidence/limitations |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | Not run | — |

Official documentation: [Codex instructions](https://developers.openai.com/codex/guides/agents-md), [Codex agents](https://developers.openai.com/codex/subagents), [Codex skills](https://developers.openai.com/codex/skills), [Claude memory](https://code.claude.com/docs/en/memory), [Claude agents](https://code.claude.com/docs/en/sub-agents), [Claude skills](https://code.claude.com/docs/en/skills).

## v0.7 plugin smoke tests

Follow the [native plugin instructions](plugins/README.md). In a disposable project and clean client profile where practical, verify catalog discovery, installation, exact skill invocation, an explicit adaptive profile, read-only audit behavior, advanced bundle opt-in, absence of duplicate manual skills, update and uninstall. Verify global/project instructions and selected agents are independent from plugin installation. Record the actual version, model, discovered components and evidence for each step. Do not infer savings from static manifests. Run [benchmarks](BENCHMARKS.md) separately.

For Codex CLI releases that expose `codex plugin add`, `list` and `remove`, use those to check package state. If the build exposes `codex debug prompt-input`, inspect a harmless prompt before install, after core install, after advanced opt-in and after uninstall. Treat it as context discovery. For a live invocation in a fresh authenticated session, attach or select the exact discovered skill on a synthetic task and retain client-visible evidence of skill loading, requested and used model/effort, and workflow execution. Record unavailable fields. For an update, verify the installed version or cached content changed using a disposable marketplace with two known revisions. Use `marketplace upgrade` for a Git-backed source. [OpenAI CLI reference](https://developers.openai.com/codex/cli/reference)

## v0.5 adapter metadata

See [capabilities](integrations/capabilities.json) and [model examples](integrations/models.json). The renderer checks file consistency, not native client acceptance. Optional [Superpowers and Ponytail](integrations/optional/README.md) coexistence is documented but not live-tested.
