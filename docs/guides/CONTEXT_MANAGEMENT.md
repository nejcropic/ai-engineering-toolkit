# Context management

Use root instructions for durable, project-wide rules; nested instructions for genuinely local constraints. README describes usage; a context index points to authoritative docs. Do not create overlapping sources of truth.

Stay in a session for related work when context is useful. Start a fresh session for unrelated tasks, or compact when necessary. Use a handoff only if unfinished or complex work needs durable state. Check current files and revision after resuming.

Use the client’s supported instruction-discovery mechanism and verify the actual loaded files. Claude Code `/memory` can help inspect instructions; use `/compact` or `/clear` as appropriate. For Codex, consult installed-client commands and instruction discovery docs. Never assume all nested rules are preloaded.

Avoid injecting large logs, binary files, datasets, generated files or secret material. `.gitignore` is not an AI access-control boundary; configure permissions separately.
