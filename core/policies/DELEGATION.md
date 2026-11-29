# Bounded delegation

Default to one main agent. Delegate only if the client exposes native agents, the role and its actual model/tools are available, the user permits the action and the task is separable with a useful expected benefit. The profile ceiling counts all worker invocations (including retries), not just concurrent workers. No recursive spawning. Do not spawn an agent for a trivial edit or ordinary test command.

- Explorer: read-only investigation with named symbols, paths and questions.
- Implementer: one bounded change, explicit writable paths, acceptance tests and interface contract.
- Tester: focused verification; default to main-agent tests unless independence or isolation materially helps.
- Reviewer: independent read-only review of a bounded diff and evidence.
- Architect: read-only analysis of a difficult decision; avoid duplicating the main plan.

Use the existing [roles](../../agents/README.md); do not assume role names enforce permissions. For concurrent writes require non-overlapping ownership or separate worktrees and explicit integration; otherwise run serially or do not delegate. Give each worker a small context packet: goal, paths, invariants, exclusions, acceptance criteria and expected output. Ask for findings/diff, tests and blockers; no full transcript. The main agent owns integration and verifies evidence. Never count a worker's claim as an independent passing test without evidence. If workers are unavailable, perform feasible checks in the main session and disclose any lost independence. High-risk work still requires independent verification; if absent, hold unsafe deployment or action.
