# Workflow profiles

Opt in per task or project; **Balanced** is the recommendation if no preference is known. Nothing here changes native settings or grants tools. Use one profile, not all four. Existing global rules still apply.

| Profile | Routine / complex reasoning | Max workers per task | Context target* | Checkpoint after failed attempts |
|---|---|---:|---:|---:|
| Minimal | fast / balanced | 0 | 30% | 1 |
| Economy | fast / balanced | 1 | 40% | 2 |
| Balanced | fast / balanced | 2 | 50% | 2 |
| Quality | balanced / strong | 2 | 60% | 2 |

*Advisory target for working context as a share of the actual available window, including inherited context where known; not a measured budget or limit. Reserve room for tools, reasoning and output. The figures are initial heuristics, not benchmark results. Zero workers means single-agent work. A ceiling is not a quota. High-risk work requires strong reasoning and independent evidence regardless of profile; if that is unavailable, stop before unsafe changes.

Use the [routing policy](../policies/ROUTING.md) with the [workflow](../workflows/ADAPTIVE_TASK.md) or the [startup prompt](../../prompts/start-here/START_ADAPTIVE_TASK.md). Defaults are in [profiles.json](profiles.json), used by the optional offline recommender. The Markdown is normative; keep its defaults synchronized with JSON. No provider credentials or runtime installation needed.
