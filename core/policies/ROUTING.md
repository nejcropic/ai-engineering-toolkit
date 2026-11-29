# Adaptive model selection and escalation

Classify the actual task, not its prompt length:

- Routine: bounded change, known approach and clear acceptance check, low risk.
- Complex: uncertain cause, cross-module changes, architecture, difficult reasoning or unclear interfaces.
- High risk: safety, security, destructive data changes, physical motion, critical concurrency or irreversible effects. High risk overrides the routine/complex choice.

Choose a profile's routine or complex tier; high risk requires the strong tier. Tiers are capability categories (fast, balanced, strong), not model IDs, costs or guarantees. Select the cheapest *verified available* tier at or above the requirement. If no qualifying tier is available, ask for a model change or stop; do not silently downgrade. The main agent cannot promise to change its own model. Report a recommended switch if the client cannot switch, and use actual client evidence to report what ran. See [native capability guidance](../../integrations/WORKFLOW_ROUTING.md).

Escalate one tier after repeated failed attempts at the profile checkpoint, or earlier when a new risk or cross-cutting uncertainty is discovered. A failed attempt means a distinct hypothesis tested against evidence, not a tool typo. First eliminate environmental blockers; missing permissions, missing hardware and unavailable dependencies are not solved by a stronger model. At strong tier, stop and report the unresolved blocker rather than restarting the same loop. If the problem changes, reclassify. An escalation is a recommendation, not automatic execution. Do not reset retry counters simply by changing session or agent.

A budget refusal or explicit model restriction takes precedence over optional delegation. Never bypass a user limit. For high-risk changes, strong model access does not replace engineering review, authorization, simulation or physical safeguards.
