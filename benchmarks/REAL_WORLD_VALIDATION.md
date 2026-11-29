# v0.8 Windows and real-world validation

**Release assessment — FAIL.** The local toolkit and both Codex bundles passed the checks below. One controlled live pilot passed, with a single synthetic task per condition. The [v0.8 evidence milestone](../ROADMAP.md) still needs comparative coverage beyond that pilot. Desktop host behavior and remaining client claims need evidence or an explicit scope decision before publication.

## Toolkit and native Codex

Tested 29 November 2026 on Windows against local v0.8 checkout `d4a5fc6`, with the changes documented below. The manifests and `pyproject.toml` identified the packages as `0.7.0` during the engineering pilot. The catalog was registered from the **local checkout**.

After the version bump, standalone Codex CLI `0.172.0` installed both `0.8.0` bundles from the local catalog in a disposable profile, discovered a skill from each bundle, and removed both bundles and the catalog. This repeat covered CLI installation and discovery.

- `uv sync --group dev` passed with access to the user uv cache. Both adapter and plugin drift checks and the repository validator passed. The full toolkit suite passed **87 tests** with two Windows symlink skips. The run used an offline, cache-free uv invocation after sync and a fresh temporary pytest base because the previous fixed base was inaccessible within the managed sandbox.
- Standalone Codex CLI **0.172.0** registered the checkout, listed and installed both bundles, and discovered six core skills followed by four engineering skills. A scratch catalog with synthetic `0.7.1` manifests updated both packages through repeated `plugin add`. Uninstall removed the matching skill rows and catalog. npm's `codex.ps1` shim was blocked by PowerShell execution policy. `codex.cmd` worked with the existing policy.
- Fresh CLI processes saw changes immediately. CLI discovery qualified names such as `aet:aet-audit` and `aet-engineering:aet-performance`. The corresponding manual names were unqualified. Running-session reload and Desktop restart behavior were untested. The earlier [evidence report](EVIDENCE.md) covers the Desktop and VS Code *bundled executables*. OpenAI's current guide lists CLI and Desktop plugin support and excludes the IDE extension as a plugin host. [CLI reference](https://developers.openai.com/codex/cli/reference) · [OpenAI plugin guide](https://learn.chatgpt.com/docs/plugins)
- A fresh authenticated, read-only CLI turn explicitly requested the two names above on synthetic data. JSONL recorded successful reads of both installed `SKILL.md` files and a result that prioritized duplication findings and specified a baseline measurement. Temporary AET installs and registration were removed from the authenticated profile. A config-override-only discovery attempt before installation had yielded no AET skill rows. Automatic selection from a short prompt and literal picker interaction remain untested. [OpenAI skill guide](https://developers.openai.com/codex/skills)
- Bundled model metadata listed Luna, Sol and Astra. The live smoke requested `gpt-6.2-sol` at `low` and completed; its JSONL did not independently report the served model or effort. This coordinating session successfully dispatched bounded subagents through its native collaboration tools. Named AET role loading, provider-selected worker settings, complete worker usage and entitlement to the other bundled models were unverified. [OpenAI subagent guide](https://developers.openai.com/codex/subagents)
- In a disposable profile, both AET bundles co-discovered with copies of installed Superpowers 7.0.1 and Ponytail 2.0.0. Installing two manual AET skills alongside the bundles exposed both copies. No same-name collision between the different plugins was observed. Debugging and review overlap with Superpowers, and refactoring overlaps with Ponytail. Workflow execution under that combined configuration was untested.

## Drone project audit and engineering workflows

The read-only audit and onboarding used the local `aet-audit` and `aet-project-onboarding` guidance. The target was clean on `feature/orbit-reconstruction` at `f7fd8a7` before and after. The Python project uses `src/drone_capture`, `pyproject.toml`, a uv lockfile, pytest, shared YAML, a standalone project context index, and a scoped examples rule. Its documents route readers to safety, architecture, measurement and reconstruction evidence. No tracked project plugin or agent configuration was present. The root and context index repeat some safety and protected-path reminders purposefully. The root owns the operational rules and the index directs readers to detail. No material conflict or missing persistent workflow warranted rewriting either file.

| Workflow | Observed outcome |
| --- | --- |
| Debugging | Archived native JPEG request 10 received a correlated payload and 60 telemetry packets, with no file announcement or JPEG fragments. The receiver was alive. Payload semantics and the timeout root cause remain open. Compare adjacent successful request boundaries in archived data or use a synthetic packet sequence. |
| Performance | The archived reference orbit had 385 tick gaps, median 50.280 ms, p95 50.717 ms and max 52.800 ms. Pose age median was 3.810 ms and p95 7.811 ms. These describe the archive. The current passive host path needs separate measurements for receive, decode, dequeue and control tick on one monotonic clock. The historical 120 Hz acquisition claim lacked its referenced CSV at the documented location. |
| Code review | In `examples/test_speed/photo_hover.py`, a fake late ground sample arriving during the operator prompt was absent from the persisted landing report. The report is saved before the prompt and confirmation tears down access to it. In `hardware/_natnet.py`, 10,000 injected frames and latest-status reads left 10,000 queued entries. Independently verify report finalization and define recorder overflow behavior before making changes. Preserve physical confirmation and all recovery guards. |
| Adaptive workflow | Balanced fit the offline orbit replay. From 386 archived ticks it recorded 144 normal and 242 slow decisions, with 150 permitted captures. Injected invalid/stale poses produced six hold ticks and blocked two captures. This shows decision behavior on replay. A changed flight path or reconstruction result remains unverified. For changes affecting flight or critical concurrency, use Quality with independent evidence and the project safety rules. |
| Handoff | Start at `f7fd8a7`, verify the worktree, and reproduce the missing final report sample with a fake driver. Keep the archived timing analysis separate from current runtime claims. Follow targeted and full verification rules for any later change. |

The local skill bodies informed the review. The project exercises were not separate native plugin turns. Targeted simulated checks passed **102 tests and four subtests**. The full suite passed **219 tests and 23 subtests** from the existing virtual environment with pytest cache and bytecode writes disabled and a temporary base. No original project files were edited. All target execution was offline or simulated.

### Proposed integration

Retain the existing instructions, model guidance and project context. Use short prompts for ordinary work. Select the core plugin explicitly for a complex diagnosis, review or handoff when workflow consistency matters. Add the engineering bundle only for recurring performance or hardware-diagnostic work. Choose one workflow owner when skills overlap. Leave global instructions, domain templates, optional agent roles and persistent profile settings out of this project setup. Minimal suits routine work, Balanced suits cross-module offline investigations, and Quality suits safety-critical review. Actual model availability and project verification rules control escalation.

Proposed single README hunk for `drone-3d-reconstruction`. It passed `git apply --check` and remains unapplied. This keeps the recommendation outside automatically loaded project instructions.

```diff
--- a/README.md
+++ b/README.md
@@ -48,3 +48,7 @@
 ## Nadaljnja navodila

+For Codex, the optional AET core bundle provides debugging, review, and
+handoff workflows. Add the engineering bundle for recurring performance
+or hardware diagnosis. Follow the project rules in [AGENTS.md](AGENTS.md).
+
 - [Priročnik za uporabo](docs/UPORABA.md) opisuje zagon posameznih skript, Wi-Fi,
```

## Benchmark and usability

A scratch reproduction of the target's root rules compared discovery only. Baseline showed zero AET rows, a two-skill manual subset showed two rows (277 UTF-8 bytes), and both native bundles showed ten rows (1,612 bytes). Core alone showed six rows (932 bytes). Manual plus native showed 12 rows, with both forms of the two duplicated skills visible. These are normalized bytes of matching metadata rows. The configurations contain different skill counts and provide no estimate of comparable request cost.

The one authenticated smoke reported 40,656 input tokens, including 35,328 cached, and 600 output tokens with zero reported reasoning output tokens. The transcript showed two read commands, two skill files inspected, zero files modified by agent tools, and no subagent activity. The provider-reported total, elapsed time, request count, charge and subscription quota were unavailable. The result met the synthetic smoke criteria with no user correction. It contributed no A/B/C trial data, test acceptance rate or savings estimate.

### Controlled live pilot

The frozen pilot used one seed-42 `bug` block in order B, A, C, with the existing fixture, prompt, scheduler and evaluator. All three disposable sessions used the same CLI 0.172.0, requested Sol at low effort, and used the same fixture hash set and no workers. B discovered the six manual core skills from a parent directory. C discovered the same six skills from the core plugin. B and C explicitly requested debugging. A had no discovered AET skills. Codex ran under a per-command Windows MXC profile with isolated writes and no tool network access. A harmless outside-file read was denied in each arm. The independent evaluator ran on fresh isolated copies after all agents finished. Two setup attempts stopped before sending model requests after preflight found a command shim problem and unwanted AET discovery in A.

| Arm | Input | Cached input | Output | Reasoning | Input + output | Wall time | Tool items | Files read / changed | Acceptance |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A baseline | 156,739 | 146,816 | 778 | 0 | 157,517 | 34.39 s | 7 | 2 / 1 | Pass |
| B manual core | 151,778 | 135,296 | 587 | 0 | 152,365 | 74.80 s | 6 | 3 / 1 | Pass |
| C native core | 152,574 | 142,976 | 791 | 0 | 153,365 | 35.06 s | 10 | 3 / 1 | Pass |

Totals add only input and output. Cached input and reasoning are included in their respective counters. Tool items count shell and file-change events. Files read counts distinct explicit content reads, including the skill file for B/C. B's compound command returned a nonzero exit after successfully printing the skill body, so a manual transcript check corrected the runner's initial skill-read flag. All three passed the three public smoke tests, independent zero/empty input checks and file-scope checks. They modified only `metrics.py`, used no hardware or workers, and took no user correction. All recovered from shell or diagnostic errors. A and C attempted reads of unrelated workflow files that the sandbox denied. First-request input, provider request/retry counts, served model/effort, billing and quota were unavailable. The pilot is one matched synthetic block with unequal cache observations. It provides no general cost, quality or savings conclusion.

The [full reference schedule](README.md#schedule-and-summarize) still has 60 planned and zero attempts in its own CSV. The one-block pilot above is a separate campaign. The target's mature instructions make it a strong minimal-integration test. Add a less optimized project with repeatable tests and genuine open tasks to measure added value.

## Fixes and remaining release checks

- The analyzer pooled subscription quota usage across different accounting windows. It now requires a common unit and window, independently of cost or token coverage. Older CSVs remain readable. Regression tests cover matching, different and missing windows, plus legacy CSVs. Updated the installation and compatibility documentation to reflect actual CLI discovery, qualified names and the optional manual installer.
- Before publication, extend the independently scored comparison beyond one task and repeat. Finish or explicitly scope Desktop UI and Claude Code claims.
- For the pending Desktop check, open a disposable project in Work/Codex. From a signed-in PowerShell, run `codex.cmd plugin marketplace add '<absolute path to the local toolkit>'` and verify with `codex.cmd plugin marketplace list --json`. Restart the Desktop app, open **Plugins → AI Engineering Toolkit**, and install `aet` and `aet-engineering`. Start a fresh chat, choose the model and effort below the composer, then select each AET skill from the picker on a synthetic read-only task. Capture actual skill reads and whether a short unqualified prompt triggers selection. Test update with a second scratch package version; remove the test bundles and the catalog afterward. [OpenAI local marketplace setup](https://developers.openai.com/plugins/build/plugins) · [OpenAI Desktop controls](https://learn.chatgpt.com/docs/app/commands)
- v0.9 priorities in order. First, document a disposable authenticated benchmark environment and ship a small comparable campaign with acceptance and usage coverage. Next, test more than one project maturity level and demonstrate clean migration from manual skills. Then simplify overlapping entry points using observed selection and rework evidence, and publish explicit per-surface support and version limits.
