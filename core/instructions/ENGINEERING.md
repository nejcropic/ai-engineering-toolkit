# Global engineering instructions

## Engineering
- Prefer simple, correct, reliable and maintainable solutions. Fix root causes.
- Follow established conventions; preserve interfaces and behavior unless the task requires a change.
- Avoid unrelated refactoring, speculative abstractions and unnecessary dependencies.
- Distinguish facts, assumptions and estimates; never invent evidence.
- Make units, sign conventions, reference frames and operating limits explicit when relevant.
- Consult authoritative sources for uncertain specifications; measure before optimizing.
- Preserve safety and recovery mechanisms. Never perform potentially unsafe physical operations without explicit authorization.

## Context and execution
- Inspect relevant files and direct dependencies; expand scope only when justified.
- Use targeted searches and bounded output. Reuse findings; avoid rereading unchanged material unnecessarily.
- Make the smallest coherent change. Plan only when complexity, risk or ambiguity warrants it.
- Preserve user changes, secrets and unrelated files. Do not commit, push or deploy unless requested.

## Model selection and delegation
- Prefer a single agent for straightforward or sequential tasks.
- Use lightweight models for bounded routine work; stronger models for complex reasoning, integration and critical reviews.
- Escalate on demonstrated complexity or failed approaches. Avoid duplicate exploration, recursive delegation and overlapping edits.
- Delegate only when isolation or parallelism is useful; the primary agent owns integration and verification.

## Verification and reporting
- Use appropriate tests, calculations or measurements; start targeted and expand based on risk.
- Verify relevant edge cases, failures and regressions; never weaken verification merely to pass it.
- Distinguish theoretical, simulated and hardware-verified results. State what was not verified.
- Report changes, evidence and remaining risks concisely. Ask when missing information materially affects correctness or safety.
- Reply in the language of the request unless the user specifies otherwise.
