# Context and session policy

1. Read project rules, task, acceptance criteria and the smallest relevant code slice. Search symbols and call sites before loading whole files. Open the surrounding context where invariants or interfaces demand it.
2. Use one workflow (prompt, native skill or approved plugin) and at most the relevant domain rules. Do not load the toolkit, all prompts, entire logs or every domain template at startup.
3. Keep a working-context target from the selected profile. If the actual remaining window is reported, compare against it and reserve space for tool output, reasoning and final output. If unknown, use qualitative indicators (repeated reads, long logs, unrelated history); never invent token counters or treat character estimates as actual usage.
4. When approaching the target, reduce repeated output and unrelated context, summarize evidence and preserve exact references. If a fresh session would help, provide a concise [handoff](../../templates/HANDOFF.md) with objective, constraints, modified files, test results, unresolved assumptions, remaining budget and attempted hypotheses. Re-read authoritative files before edits; a summary is not a source of truth.
5. Keep unrelated work separate. Do not persist temporary context by default. Protect secrets and private logs. A session reset may reduce context but does not erase billed usage or grant new permission.

Distinguish actual provider usage, context occupancy, subscription quota and estimated cost. A hard token/cost limit needs native enforcement; do not claim one based on this document. If the user supplies a limit that cannot be monitored, disclose the limitation and ask before expensive additional work. A budget target never justifies dropping safety or correctness checks.
