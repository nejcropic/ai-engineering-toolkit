# v0.8 evidence report

For follow-up evidence from an authenticated standalone CLI session and the real-world project audit, see [Windows and real-world validation](REAL_WORLD_VALIDATION.md).

Run on 2026-11-29 against toolkit commit `c5f29d3119a1a415e506d1408429c520a79d4d8d`, with the v0.7.0 packages on Windows NT `10.0.26300.0`. Each CLI smoke used a fresh disposable `CODEX_HOME`, a scratch marketplace copy and an empty working directory.

| Client | Step | Observed result |
|---|---|---|
| Standalone Codex CLI `0.172.0`, Desktop and extension bundled CLIs `0.171.0-alpha.13.2` | Discovery | `codex plugin marketplace add <local-directory> --json` and `marketplace list --json` registered `aet-toolkit`. `codex plugin list --marketplace aet-toolkit --available --json` reported both v0.7.0 bundles available and uninstalled on all three executables. |
| Same three executables | Install and context discovery | `codex plugin add <name>@aet-toolkit --json` reported v0.7.0 for each. `codex debug prompt-input 'Smoke marker.'` showed neither marker skill initially, `aet-debugging` only after core install, then both `aet-debugging` and `aet-refactoring` after advanced install. |
| Same three executables | Local update | Changed each scratch package's portable and overlay manifests to synthetic v0.7.1. Repeated `codex plugin add <name>@aet-toolkit --json`. Install output and a fresh list reported v0.7.1 for both bundles, enabled. |
| Standalone Codex CLI `0.172.0` | Git marketplace refresh | `marketplace add` rejected a scratch Git repository's `file://` source with `invalid marketplace source format`. Git-backed refresh was unexecuted. |
| Same three executables as local install | Uninstall | `codex plugin remove <name>@aet-toolkit --json` removed each package. The prompt inspector lost its marker skill after each removal, and the list showed both uninstalled. `codex plugin marketplace remove aet-toolkit --json` removed the catalog registration. |
| Same three executables as local install | Model invocation | Unexecuted. `codex login status` returned `Not logged in` (exit 1) in all disposable profiles. |
| Codex Desktop `26.1120.6357.0` and Codex VS Code extension `26.1120.50957` | Host UI lifecycle and model picker | Bundled executables tested directly as above. Isolated authenticated host UI lifecycle and model checks were unavailable. |
| Claude Code | All steps | Unavailable. No `claude` executable on PATH or at the checked per-user native and npm paths. Version, model and effort unavailable. |
| SolidCraft `0.51.2` | Optional CAD integration | Windows executable product version detected. CAD and MCP behavior checks were unexecuted. The v0.7 marketplace packages target Codex and Claude Code. |

The CLI emitted a warning about skipping helper PATH alias creation under the temporary profile. The lifecycle and context-inspection commands above still completed. The read-only and adaptive behavior checks require a model turn and remain open. [OpenAI CLI reference](https://developers.openai.com/codex/cli/reference) · [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) · [Anthropic plugin management](https://code.claude.com/docs/en/plugins/install)

All three executables returned the same adapter model entries from `codex debug models --bundled`. The bundled defaults were `low` for `gpt-6.2-sol` and `gpt-6.2-astra`, each listing `low`, `medium`, `high`, `xhigh`, `max` and `ultra`. The bundled default for `gpt-6-luna` was `medium`, with the same listed efforts through `max`. Account entitlement and observed provider model/effort are unavailable.

## Controlled trials

The [reference schedule](README.md#schedule-and-summarize) uses seed 42 and three repeats. A, B and C each have 18 scheduled trials. D has six across the two refactor tasks. All 60 are unexecuted per client because an authenticated, isolated benchmark profile was unavailable. No benchmark prompts were submitted. [Raw results](results.csv) contains a header and zero attempts. Acceptance rates, regressions, context overhead, elapsed-time differences, and cost or quota per accepted task remain unmeasured. No savings estimate was produced.

## Offline validation

- `uv sync --locked --offline --group dev` resolved the committed lock using the existing local cache.
- With `uv --no-cache run --offline --no-sync python -B`, both drift checks (`scripts/render_integrations.py --check` and `scripts/build_plugins.py --check`) and `scripts/validate.py` passed.
- `uv --no-cache run --offline --no-sync python -B -m pytest tests -v` passed 83 tests and skipped two Windows symlink cases. With the same prefix, `-m pytest tests/test_evidence.py tests/test_evaluator.py -q` passed 24 tests. Both runs used `--basetemp` with a fresh Windows temporary directory because the existing `.pytest-tmp` was inaccessible in the sandbox.
- The schedule and analyzer reported 60 planned, zero attempted and 60 unexecuted on the empty results CSV. The tracked prompts, fixtures and evaluator matched the starting commit.
