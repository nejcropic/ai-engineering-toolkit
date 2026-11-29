# SolidCraft integration (optional)

SolidCraft is a parametric CAD application, not a third standalone coding-agent runtime. Use this integration for designing mechanical parts and assemblies, or use the ordinary Rust project workflow when contributing to SolidCraft's source code. This is an independent toolkit, not an official SolidCraft extension.

## Pick one workflow

| Workflow | Setup | Toolkit components |
|---|---|---|
| In-app Assistant (ACP coding agent or API/local model) | Preferences > AI > Agents; choose an available tool-capable agent | [Custom instructions](INSTRUCTIONS.md), [starter](../../prompts/start-here/START_SOLIDCRAFT_PROJECT.md), prompts below |
| External Codex/Claude Code + MCP | Configure the server explicitly in your coding client | Existing global/project instructions; optional [CAD skill](../../skills/aet-cad-design/SKILL.md), [mechanical CAD domain](../../domains/MECHANICAL_CAD.md) |
| Headless automation | Dedicated SolidCraft MCP process per independent design | Same external workflow; fixed versions, repeatable scripts and independent verification |

## In-app Assistant

1. Open Preferences > AI > Custom instructions. Back up or merge your existing text with [INSTRUCTIONS.md](INSTRUCTIONS.md). Paste its content, not a path. The documented limit is 4000 characters; check the merged text and keep it short.
2. Choose an agent in Preferences > AI > Agents and start a new chat. Confirm its actual model and permissions. Use Ask every time initially on valuable designs. The custom text applies across designs, not to external MCP clients.
3. Open the intended design or a disposable blank document. Paste one relevant task prompt with dimensions and constraints. Attach only relevant selections, drawings or files using the app's supported controls. Do not assume the agent can read arbitrary project files, discover custom skills or spawn subagents inside the Assistant.

The app provides its own MCP server (`solidcraft-app`); do not add a second server merely for in-app use. External coding clients have separate instructions and access policies. Choose models by task complexity and measure usage; do not assume an ACP adapter exposes the same model controls as a terminal client.

## External MCP client

Install SolidCraft/its CLI using the official instructions; verify the version and executable first. For a disposable headless session, the documented CLI entry point is `solidcraft-cli mcp --headless`. Configure it in the chosen client's supported MCP settings. Example for Claude Code (only run if you intend to register a server):

```sh
claude mcp add solidcraft -- solidcraft-cli mcp --headless
```

Example Codex TOML fragment (merge into the intended configuration; do not overwrite existing settings):

```toml
[mcp_servers.solidcraft]
command = "solidcraft-cli"
args = ["mcp", "--headless"]
```

These examples assume an installed CLI on PATH. They are not applied automatically. For live desktop bridging, follow the official MCP instructions, verify the target document and explicitly authorize access. Use narrow file grants for external sessions (`--allow-path` and `--require-allow-path` where supported); never grant unrestricted file access for convenience. Do not share a mutable design session among concurrent workers.

## Efficient CAD workflow

Use the native skill reference relevant to the task; do not copy upstream skills into this toolkit. The native `skill_reference` tool is useful when the agent cannot read local files. Use `version` to verify the build and session mode. Use filtered `list_commands` and `describe_command` only when needed; prefer concise measurement responses. See the official command schemas for the installed version before using commands. Bounded batches, dry runs and numerical expectations reduce rework; check rollback results and do not assume all external actions can be undone.

## Next steps

- [New CAD design](DESIGN_PART.md), [Edit design](EDIT_DESIGN.md), [Check design](VERIFY_DESIGN.md).
- [Read-only environment audit](../../prompts/auditing/AUDIT_SOLIDCRAFT.md) and [approved optimization](../../prompts/auditing/OPTIMIZE_SOLIDCRAFT.md).
- [CAD benchmark protocol](BENCHMARK.md) and [compatibility status](../../COMPATIBILITY.md).

Official references (reviewed November 2026): [Agent chat](https://docs.solidcraft.io/guide/agent-chat.html), [MCP guide](https://docs.solidcraft.io/guide/mcp.html), [upstream modeling skills](https://github.com/tangency-labs/solidcraft/tree/main/skills). No SolidCraft binary or live session was tested by this toolkit release. No upstream code or skill bodies are redistributed.
