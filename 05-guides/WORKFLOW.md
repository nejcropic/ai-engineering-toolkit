# Daily workflow

1. Select an appropriate model and open the relevant project. Confirm instruction discovery after setup changes.
2. For a small task, state the requested change. For a larger task, specify scope, invariants and acceptance criteria. Use an optional task prompt if useful.
3. Plan only when ambiguity, risk or dependencies warrant it. Review design before high-impact implementation.
4. Implement with one agent by default. Delegate only when beneficial; preserve the user’s existing edits.
5. Run focused verification, then expand based on risk. Review the diff. Distinguish simulated from hardware validation.
6. Update authoritative docs only when affected. Record a short handoff if unfinished work needs a new session.
7. Inspect results and usage. Escalate or simplify the workflow based on evidence.

For independent critical reviews, provide the diff and relevant invariants, not the entire implementation conversation. Keep human approval for physical operations, deployment or irreversible changes.
