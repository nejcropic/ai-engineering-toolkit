# Adaptive engineering workflow

Use this only for tasks where selecting a workflow or model is useful. A normal direct prompt is sufficient for trivial work.

1. Identify goal, acceptance criteria, project constraints and risk. Classify routine, complex or high risk. Select one profile (default Balanced), and confirm available client capabilities; unknown is not available.
2. Apply the [routing](../policies/ROUTING.md) policy. If the recommended main tier differs from the active model and cannot be selected natively with authorization, report the suggested switch; never claim it occurred. For routine work use the main agent unless there is a concrete reason to delegate.
3. Read only relevant context under the [context policy](../policies/CONTEXT_BUDGET.md). Select one existing prompt or skill if useful; choose the task-specific [domain](../../domains/README.md) only as needed.
4. Implement or analyze the smallest sufficient change. Use the [delegation policy](../policies/DELEGATION.md) only if independent work is genuinely beneficial and available. Keep scope and evidence under main-agent control.
5. Verify according to [verification](../policies/VERIFICATION.md). If a distinct approach fails, record the hypothesis and evidence, then escalate or stop at the profile checkpoint. Reclassify if risk increases. If permission or environment blocks work, report the blocker instead of escalating.
6. Return result, verification evidence, unresolved limitations and any proposed model/session change. Stop when done. Report actual usage only if measured.

A lightweight decision is enough: `profile / complexity / risk / proposed tier / reason / checks`. No separate planning artifact is required unless the task needs one.
