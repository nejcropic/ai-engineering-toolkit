# Optional manual component manager

Prefer the [native plugins](../plugins/README.md) for reusable workflows. Use this dependency-free Python 3.11+ helper when native plugins are unavailable, for a deliberately small selection of individual skills, or for optional native agent and global instruction files. Existing manual copy/merge procedures remain valid. No automatic settings edits, shell hooks, network access or permission changes.

The manager operates on one explicitly selected component in an explicitly selected destination. It never guesses configuration directories or silently overwrites unmanaged files. Always check your client's actual discovery paths and review model IDs and agent permissions before installation. On Windows, use PowerShell and `$HOME`; adjust paths for custom homes or project scope.

Example (PowerShell, from the toolkit repository):

```powershell
python scripts/install.py install --client codex --component agents --name aet-explorer --destination "$HOME/.codex/agents"
python scripts/install.py install --client codex --component agents --name aet-explorer --destination "$HOME/.codex/agents" --apply
```

On Linux/macOS, use `"$HOME/.codex/agents"` in the same command. For Claude Code use `--client claude-code` and `$HOME/.claude/agents`. For a manual skill choose `--component skills --name aet-debugging` and the Codex `$HOME/.agents/skills` or Claude `$HOME/.claude/skills` directory. For a global instruction file choose `--component instructions --name global` and `$HOME/.codex` or `$HOME/.claude` respectively. **Do not use `instructions` to replace an existing file:** back up and merge its content manually instead.

Dry run is the default. Add `--apply` only after inspecting the target. The `update` and `uninstall` actions use the same component options. They act only on files previously installed by this helper whose bytes still match its recorded SHA-256 hash. Locally modified or unmanaged files are refused; reconcile them manually. Updating an unchanged file is a no-op. Uninstall does not remove unrelated files or directories.

The destination contains `.aet-managed.json` (local ownership and hashes) and, for updates/removals, `.aet-backups/<unique-id>/` with the prior component bytes (`component.bak`), prior ownership state (`state.bak`) and relative path (`path.txt`). Review backups before deleting them. Backups are not installed skill/agent definitions. The manager uses a cooperating-process lock and atomic file replacements; it is not a multi-file transaction or a security sandbox. If interrupted, inspect the state, target and backups before retrying. Remove a stale `.aet-managed.lock` only after verifying that no installer is running. Do not run it concurrently with manual configuration edits.

Do not install a manual copy of a skill that is already provided by an enabled plugin. The helper detects conflicts at the selected target path, not across all client scopes or semantic instructions. Use the [read-only audit](../prompts/auditing/AUDIT_CONFLICTS.md) for a broader review, including Superpowers and Ponytail. Verify native discovery, actual model usage and permissions in a fresh session. No token savings or compatibility are guaranteed.
