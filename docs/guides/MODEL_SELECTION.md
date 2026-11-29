# Model selection

Use the least expensive model that reliably solves the task. Names and availability depend on client, version and account.

| Work | Codex example | Claude Code example |
|---|---|---|
| Routine edits, focused tests, docs | Luna | Haiku |
| Normal implementation and debugging | Sol | Sonnet |
| Complex design, concurrency, safety-critical review | Astra | Opus or Fable (if available) |

Start with moderate reasoning for normal development; use lower effort for routine tasks and higher effort for genuinely difficult tasks where supported. Escalate when a well-scoped attempt fails or the risk justifies it. Do not automatically use a separate orchestrator or reviewer. Configure actual model routing natively, not by relying solely on Markdown. These are suggested roles, not measured model equivalences.
