# Client integrations

Prefer [native plugins](../plugins/README.md) for skills. Native adapter files remain canonical generated manual-install examples for global rules and optional agents. See the [manual component manager](../docs/INSTALLATION.md).

- [Codex](codex/README.md)
- [Claude Code](claude-code/README.md)
- [SolidCraft](solidcraft/README.md): CAD-specific guidance, not a coding-client adapter.
- [Optional external plugins](optional/README.md)

[models.json](models.json) holds example role model/effort settings and client-specific tool metadata. [capabilities.json](capabilities.json) records integration assumptions, not negotiated capabilities. [Compatibility](../COMPATIBILITY.md) documents what is and is not verified.

Maintainers edit canonical role bodies in [agents/roles](../agents/roles/) and global rules in [core](../core/instructions/ENGINEERING.md), then run `python scripts/render_integrations.py`. Commit the generated files so users can install manually without Python. This does not update anyone's installed configuration. `--check` is read-only.
