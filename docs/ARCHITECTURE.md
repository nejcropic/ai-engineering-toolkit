# Architecture

The toolkit is a provider-neutral library distributed manually or through generated native plugins, not a runtime framework. Shared instructions and roles are maintained once. Checked-in native adapters are rendered by a maintainer-only script. SolidCraft keeps its own concise CAD instructions because its in-app assistant and external MCP clients have different capabilities.

| Layer | Purpose |
|---|---|
| core | Shared instructions, opt-in profiles and adaptive workflow policies |
| agents | Canonical role bodies |
| integrations | Native installable files, model examples, CAD guides and optional coexistence guides |
| skills | Portable opt-in skill directories (canonical plugin source) |
| plugins | Generated Claude Code/Codex packages with disjoint core and advanced skill bundles |
| domains | Engineering-specific templates |
| prompts | Setup, development, auditing and entry points |
| templates | Reusable task, plan and handoff formats |
| benchmarks | Fixed workloads and independent acceptance evaluator |
| docs / examples | Guidance and practical examples |
| scripts / tests | Offline maintainer tooling, plugin rendering, optional advisory routing and manual component management |

Keep native adapters self-contained. Do not rely on imports from a toolkit path after copying a file. Do not load all layers at session startup. See [migration](MIGRATION_0.5.md) and [contribution guidance](../CONTRIBUTING.md).
