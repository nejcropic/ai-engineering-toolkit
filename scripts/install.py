"""Opt-in manual component manager; native plugin lifecycle belongs to the client."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
STATE = ".aet-managed.json"
LOCK = ".aet-managed.lock"
NAME = re.compile(r"aet-[a-z0-9]+(?:-[a-z0-9]+)*\Z")
DIGEST = re.compile(r"[a-f0-9]{64}\Z")


def digest(content):
    return hashlib.sha256(content).hexdigest()


def safe_path(root, relative):
    path = root
    for part in Path(relative).parts:
        if part in ("..", ".") or Path(part).anchor:
            raise ValueError("unsafe relative path")
        path = path / part
        if path.is_symlink():
            raise ValueError(f"symlink is not managed: {path}")
    return path


def component_path(client, component, name):
    if client not in ("codex", "claude-code"):
        raise ValueError("unknown client")
    if component == "instructions" and name == "global":
        filename = "AGENTS.md" if client == "codex" else "CLAUDE.md"
        return f"integrations/{client}/{filename}", filename
    if not NAME.fullmatch(name):
        raise ValueError("expected an aet-* component name")
    if component == "agents":
        filename = name + (".toml" if client == "codex" else ".md")
        return f"integrations/{client}/agents/{filename}", filename
    if component == "skills":
        filename = f"{name}/SKILL.md"
        return f"skills/{filename}", filename
    raise ValueError("unknown component")


def state_for(root):
    path = safe_path(root, STATE)
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or raw.get("schema_version") != 1 or not isinstance(raw.get("files"), dict):
        raise ValueError("invalid managed-file state")
    files = raw["files"]
    if not all(isinstance(v, str) and DIGEST.fullmatch(v) for v in files.values()):
        raise ValueError("invalid managed-file digest")
    return files


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temp = Path(f.name)
            f.write(data)
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def inspect(action, client, component, name, destination, source_root=ROOT):
    if action not in ("install", "update", "uninstall"):
        raise ValueError("unknown action")
    root = Path(destination).expanduser().absolute()
    if root.is_symlink() or (root.exists() and not root.is_dir()):
        raise ValueError("destination must be a real directory")
    root = root.resolve()
    source_rel, relative = component_path(client, component, name)
    target = safe_path(root, relative)
    state = state_for(root)
    old = target.read_bytes() if target.exists() else None
    owned = state.get(relative)
    if action == "install":
        if old is not None or owned is not None or (
            component == "skills" and target.parent.exists() and any(target.parent.iterdir())
        ):
            raise ValueError(f"destination already exists or is managed; use update or merge manually: {target}")
    else:
        if owned is None or old is None or digest(old) != owned:
            raise ValueError(f"not managed, missing or locally modified; no changes made: {target}")
    new = None
    if action != "uninstall":
        source = safe_path(Path(source_root), source_rel)
        if component == "skills" and any(p.name != "SKILL.md" or p.is_symlink() for p in source.parent.iterdir()):
            raise ValueError("manual installer supports self-contained single-file skills only")
        new = source.read_bytes()
    return root, relative, target, state, old, new


def manage(action, client, component, name, destination, *, apply=False, source_root=ROOT):
    plan = inspect(action, client, component, name, destination, source_root)
    root, relative, target, state, old, new = plan
    if not apply:
        return f"DRY RUN: {action} {target}" + (" (unchanged)" if old == new else "")
    root.mkdir(parents=True, exist_ok=True)
    lock = safe_path(root, LOCK)
    # Exclusive lock protects cooperating installer processes; do not run alongside manual edits.
    with lock.open("x", encoding="utf-8"):
        pass
    try:
        root, relative, target, state, old, new = inspect(action, client, component, name, root, source_root)
        if old == new:
            return f"Unchanged: {target}"
        state_path = safe_path(root, STATE)
        backup = None
        if old is not None:
            backup = safe_path(root, f".aet-backups/{uuid4().hex}")
            backup.mkdir(parents=True, exist_ok=False)
            # Use .bak names so backups cannot be discovered as native skills or agents.
            (backup / "component.bak").write_bytes(old)
            (backup / "state.bak").write_bytes(state_path.read_bytes())
            (backup / "path.txt").write_text(relative + "\n", encoding="utf-8")
        if new is None:
            target.unlink()
            state.pop(relative)
        else:
            atomic_write(target, new)
            state[relative] = digest(new)
        try:
            atomic_write(state_path, (json.dumps({"schema_version": 1, "files": state}, indent=2, sort_keys=True) + "\n").encode())
        except OSError:
            # State update failed: restore the component. Backups remain available.
            if old is None:
                target.unlink(missing_ok=True)
            else:
                atomic_write(target, old)
            raise
        return f"{action}: {target}" + (f"; backup: {backup}" if backup else "")
    finally:
        lock.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "update", "uninstall"))
    parser.add_argument("--client", required=True, choices=("codex", "claude-code"))
    parser.add_argument("--component", required=True, choices=("agents", "skills", "instructions"))
    parser.add_argument("--name", required=True, help="aet-* component name or global for instructions")
    parser.add_argument("--destination", type=Path, required=True, help="exact client discovery directory; no guessing")
    parser.add_argument("--apply", action="store_true", help="perform the operation (default is dry run)")
    args = parser.parse_args()
    try:
        print(manage(args.action, args.client, args.component, args.name, args.destination, apply=args.apply))
        print("Verify native discovery; do not install manual and plugin copies of the same skill.")
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
