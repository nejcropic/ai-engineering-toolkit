# Prompt — onboard an existing repository

Target AI tool: [Codex / Claude Code / both]

Inspect the repository using targeted discovery: current instructions, README, relevant manifests, package boundaries, entry points, tests and safety documentation. Expand only when necessary. Do not scan generated artifacts, caches, datasets or secret files.

Create or update the root project instructions with verified project-specific conventions, commands, API boundaries, invariants and safety requirements. Use scoped instructions only for unique local rules. Reuse existing docs; create an optional short context index with links to authoritative sources if useful. Do not duplicate facts or invent architecture.

Preserve user settings, uncommitted edits and all existing safety rules. Do not change application code, tests, dependencies or permissions. Use one agent. Review the diff, report instruction discovery assumptions, remaining gaps and what was not verified.
