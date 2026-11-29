# Agents and skills

Single-agent execution is the default. Delegate when tasks are independent, expensive in context or benefit from a distinct perspective. Give each worker a bounded objective, relevant files, permissions, acceptance criteria and concise output requirements. Avoid overlapping edits and recursive delegation. The primary agent integrates results and verifies the final change.

A custom agent is useful for a repeated role (e.g. read-only explorer or routine test worker). A skill is useful for a repeated specialized workflow (e.g. benchmark protocol or firmware review). Do not create a skill for every prompt or require it on all tasks. Start with manual prompts; automate only repeated, demonstrably useful workflows.

Keep tool-specific agent definitions separate from shared project rules. Use native settings to restrict capabilities and select models. Inspect existing plugins, skills and permissions before changes; do not bypass restrictions.

References: https://code.claude.com/docs/en/sub-agents ; https://developers.openai.com/codex/guides/agents-md
