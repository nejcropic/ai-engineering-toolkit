---
name: aet-adaptive-task
description: "Select a bounded workflow, model tier and verification strategy for a complex engineering task or when a profile is explicitly requested."
---

# Adaptive engineering task

Use only when workflow selection is useful. A direct prompt is enough for trivial tasks. Respect project constraints, user budgets and authorization. Select one profile, default Balanced. These are advisory targets, not enforced limits.

| Profile | Routine / complex tier | Max workers | Context target | Failed-attempt checkpoint |
|---|---|---:|---:|---:|
| Minimal | fast / balanced | 0 | 30% | 1 |
| Economy | fast / balanced | 1 | 40% | 2 |
| Balanced | fast / balanced | 2 | 50% | 2 |
| Quality | balanced / strong | 2 | 60% | 2 |

1. Identify acceptance criteria, complexity and risk. Routine means bounded, low-risk work with a known approach; complex includes uncertain causes and cross-module changes. High risk (safety, security, destructive data changes, physical motion, critical concurrency or irreversible effects) overrides the profile and requires strong reasoning and independent evidence. Stop before unsafe changes if these are unavailable.
2. Choose the cheapest verified available tier at or above the required tier. Tiers are not model IDs. Never claim a runtime model switch or a hard budget without client evidence. Recommend a switch or stop if the required tier is unavailable; do not silently downgrade.
3. Inspect project rules and only relevant files, symbols, call sites and domain constraints. Use bounded output. Reserve space for tools, reasoning and output; targets apply only to a known actual context window. When unknown, use qualitative indicators. Never invent usage numbers. Summarize or hand off when useful; do not load all skills or domain templates.
4. Default to one agent. Delegate only if authorized, a native role and actual model/tools are available, and independent or parallel work has clear value. Count all worker invocations including retries against the ceiling; no recursive spawning or overlapping writes. Give each worker a bounded task, paths, invariants and checks; the primary agent verifies and integrates.
5. Use targeted checks for routine tasks, regression and relevant integration checks for complex tasks, and independent domain evidence for high-risk work. Preserve safety and recovery; never operate hardware or make irreversible changes without explicit authorization and safeguards.
6. Escalate one tier after distinct evidence-tested failed attempts at the checkpoint, or earlier if risk increases. Environment, dependency and permission blockers are not solved by stronger models. Do not reset retry counts across agents or sessions. At strong tier, stop and report an unresolved blocker instead of repeating the same loop.

Return the result, verification evidence, open limitations and suggested model/session changes if needed. A concise profile / complexity / risk / tier / reason / checks decision is sufficient; no mandatory plan or handoff. Report actual usage only when measured. Stop once acceptance and verification are met.
