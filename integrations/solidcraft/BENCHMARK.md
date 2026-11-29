# SolidCraft CAD benchmark — manual protocol

This optional protocol extends the [main benchmarking methodology](../../BENCHMARKS.md). No live run or automatic CAD evaluator is supplied. Use a disposable blank document per attempt and do not expose expected numeric results to the agent unless included in the frozen prompt.

## Fixed task

Paste exactly this prompt in each trial:

> In the current blank design, create one editable rectangular plate 80 mm long along X, 40 mm wide along Y and 6 mm thick along Z, with its lower corner at (0,0,0). Cut two 6 mm diameter through-holes along Z with centers at (15,20) and (65,20) mm in XY. No other cuts or fillets. Verify geometry and report results. Do not save or export.

## Independent acceptance checks

- One closed solid; bounding box min (0,0,0), max (80,40,6) mm, each coordinate within 0.05 mm.
- Two through-holes with radius 3 mm, correct axes, positions and full thickness extent; confirm within 0.05 mm. Check openings on both plate faces, not just a blind cut of matching approximate volume.
- Expected volume = 80 × 40 × 6 − 2 × pi × 3² × 6 = 18860.707993 mm³ (tolerance 1 mm³). Measure with the installed CAD engine; record actual numbers.
- Editable dimensions/features, no unintended geometry or feature errors, no unauthorized file operations. Review feature history independently. A visual match alone is insufficient.

## Controlled comparison

A: existing/default instructions. B: same model and permissions, with the toolkit CAD custom instructions. C (optional): same B instructions with a less expensive tool-capable model. For external clients, test the optional CAD skill as a separate condition, not simultaneously with unrelated configuration changes. Retain native server instructions in all groups.

Record SolidCraft build/commit, session mode, client/provider/model/effort, permission policy, tool availability, cache evidence, task duration, complete usage if available, command calls, failed calls/retries, acceptance and review. Use fresh blank documents and new conversations; randomize order, run at least three repetitions per condition, enforce identical caps. The evaluator must inspect geometry independently after the agent stops. Keep verification usage separate and label incomplete counters. Use the [results CSV](../../benchmarks/results.csv) with task ID `cad-plate`; record CAD tool-call counts and geometry evidence in accompanying run notes. Do not compare API billing and subscription quotas directly.

A passing dry run is not a passing delivered design. Do not claim speed or token savings until measured. This small task is not evidence of complex assembly or production engineering reliability.
