# Adaptive workflow examples

These are recommendations, not measured outcomes. Replace model tiers with verified models in your client. The optional offline recommender accepts a task classification, not free-form natural language.

| Task | Profile | Expected route | Verification |
|---|---|---|---|
| Fix a typo or small parser edge case | Minimal | fast, no workers | targeted check |
| Add a bounded CSV export option | Economy | fast, no worker unless useful independent work exists | round-trip and regression |
| Investigate intermittent acquisition stalls | Balanced | balanced; bounded explorer only if useful | deterministic timeout/recovery tests and timing evidence |
| Redesign torque-control safety limits | Quality | strong; independent review if available | simulation, failure modes, independent checks, authorization before hardware |
| Modify a SolidCraft bracket | Balanced | classify geometry and fit risk; use app controls if exposed | independent dimensions and clearance checks; no assumed subagents |

Example Claude Code task (after installing only the relevant optional roles):

> Use Economy. Fix the queue timeout without changing the public API. Use Haiku for a bounded independent investigation only if useful and available; if concurrency invariants are uncertain, recommend escalation. Run the focused regression tests and report evidence. Do not operate hardware.

Example Codex task:

> Use Balanced. Profile the streaming buffer and improve throughput without losing samples. Use the existing performance skill if installed; keep one workflow owner. Measure before and after under the same workload. If the current model cannot handle the cross-module issue, recommend a stronger verified tier.

Use [START_ADAPTIVE_TASK](../prompts/start-here/START_ADAPTIVE_TASK.md) for a complete entry point.
