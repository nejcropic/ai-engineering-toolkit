# Token optimization

- Scope prompts to the outcome, invariants and acceptance criteria. Do not repeat permanent instructions.
- Keep automatic instruction files short. Read technical docs conditionally, not on every task.
- Use targeted searches and bounded command output; prefer a concise test failure over full logs.
- Run one agent by default. Delegate independent or high-output investigations only when worthwhile.
- Avoid repeated attempts with an inadequate model; escalate or collect missing evidence.
- Retain context for related tasks; start fresh or compact when switching topics or when context becomes noisy. Compaction can lose detail; record important decisions first.
- Use skills for recurring, specialized workflows; avoid loading every workflow into permanent instructions.
- Keep unused plugins/MCP tools disabled when appropriate. Respect existing permissions and team policy.
- Track actual usage and quality together. Cache discounts, reasoning tokens and subscription quotas mean raw token counts are not necessarily cost.

References: https://code.claude.com/docs/en/costs ; https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
