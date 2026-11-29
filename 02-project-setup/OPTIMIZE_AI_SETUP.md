# Prompt — optimize existing AI instructions

Target AI tool: [Codex / Claude Code / both]

Audit the current instruction hierarchy, context docs, agent definitions, skills and relevant configuration. Optimize for verified results per token, not maximum delegation.

- Identify conflicting, stale, redundant or unnecessarily mandatory instructions. Preserve safety and behavioral invariants.
- Keep global preferences separate from project-specific rules. Move genuinely local guidance to supported scoped files. Move long recurring workflows to on-demand skills only when justified.
- Avoid mandatory whole-repository scans, planning, subagents, repeated reviews and full suites for trivial edits. Keep verification proportional to risk.
- Use native model/effort and permission settings only when requested and supported by the installed version. Do not weaken permissions or silently change global files.
- Update only the project instruction and relevant context documentation files; propose other configuration changes separately. No source/test changes, dependency installation or hardware operations.

Use one agent. Check that no critical instruction is lost. Report changes, remaining conflicts, and how to measure whether the setup improved.
