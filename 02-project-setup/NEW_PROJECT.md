# Prompt — initialize a new project

Target AI tool: [Codex / Claude Code / both]
Project goal: [description]
Technology, constraints and requirements: [known facts]

Set up minimal AI development guidance for this project. Use the existing repository and stated requirements; identify missing decisions rather than inventing them. If no implementation exists, treat proposed architecture as provisional.

- Establish a concise root instruction file using the selected tool's supported convention. Include only project-specific rules, commands, boundaries and safety constraints. Preserve existing user settings and files.
- Reuse README and existing documentation. Create a short context index only when it prevents meaningful rediscovery. Add scoped rules only where uniquely useful.
- Identify relevant validation commands and distinguish untested plans from verified facts. Do not install dependencies, scaffold application code, run physical hardware or implement the project unless explicitly requested.
- Do not create skills, custom agents, hooks or permissions changes merely as scaffolding.

Use one agent. Make only agreed setup/documentation changes. Report files, key assumptions and decisions that remain open.
