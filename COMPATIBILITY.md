# Compatibility

Static validation checks the repository's definition structure; it does not establish native client parsing, discovery, permission enforcement, model entitlement or model selection. No live Codex or Claude Code session has been verified for this release candidate.

| Component | Configuration | Static check | Live client/version |
|---|---|---|---|
| Codex instructions | `AGENTS.md`, including nested project rules | Files/links | Not tested |
| Claude Code instructions | `CLAUDE.md`; repository maintenance imports `AGENTS.md` | Files/links | Not tested |
| Codex agents | `.toml`: name, description, model, model_reasoning_effort, developer_instructions | TOML and required fields | Not tested |
| Claude Code agents | `.md`: YAML frontmatter, model aliases, tools, optional effort | YAML and required fields | Not tested |
| Codex skills | `SKILL.md`, `name` and `description` | YAML and folder/name matching | Not tested |
| Claude Code skills | Same portable definitions | YAML and folder/name matching | Not tested |
| Benchmark evaluator | Python 3.11+; stdlib only | Regression tests in CI | Not an AI client |

The optional Codex agent files ship example model IDs `gpt-6-luna`, `gpt-6.2-sol` and `gpt-6.2-astra`; Claude examples use `haiku`, `sonnet` and `opus`. Availability and accepted effort values depend on your installed client and account. Replace unsupported values in your installed copies with a model/effort available in your client; do not silently assume fallback. Read-only role instructions are not a security boundary.

## Live smoke-test checklist

Use a temporary repository and test only selected components. Keep normal permission policies. Record client/version, platform, model actually used, effort, discovery paths, date, and result/error. Do not upload secrets or private logs.

1. Record `codex --version` or `claude --version` as appropriate. Install one global or project instruction file; verify discovery in a fresh session (Claude `/memory` where supported). Test a harmless project-specific convention, including a nested rule if relevant.
2. Install one explorer agent from [agents](06-agents/README.md). Ask the primary agent to locate one symbol using that named role. Verify role discovery and the model actually selected from client evidence. Confirm no writes occurred. Test a tester/implementer separately if using them.
3. Install one skill from [skills](07-skills/README.md); invoke it explicitly on a small synthetic task. Verify discovery and workflow execution, not just the model's claim that it loaded the skill.
4. Record pass, fail or unavailable for each component. Report unexpected fallback and unsupported effort/model fields. Run usage comparisons separately using [BENCHMARKS.md](BENCHMARKS.md).

Use this table in a report or contribution:

| Date | Client/version | OS | Component | Requested model/effort | Observed model/effort | Result | Evidence/limitations |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | Not run | — |

Official documentation: [Codex instructions](https://developers.openai.com/codex/guides/agents-md), [Codex agents](https://developers.openai.com/codex/subagents), [Codex skills](https://developers.openai.com/codex/skills), [Claude memory](https://code.claude.com/docs/en/memory), [Claude agents](https://code.claude.com/docs/en/sub-agents), [Claude skills](https://code.claude.com/docs/en/skills).
