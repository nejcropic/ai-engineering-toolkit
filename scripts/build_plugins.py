"""Render native plugin packages from canonical skills. Never install plugins."""
from __future__ import annotations

import argparse
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE = "aet-toolkit"
REPO = "https://github.com/nejcropic/ai-engineering-toolkit"
CLIENTS = ("claude-code", "codex")
BUNDLES = {
    "aet": (
        "Core engineering workflows: onboarding, adaptive task routing, debugging, review, audit and handoff.",
        ("aet-project-onboarding", "aet-adaptive-task", "aet-debugging", "aet-code-review", "aet-audit", "aet-handoff"),
    ),
    "aet-engineering": (
        "Optional performance, refactoring, hardware diagnostics and mechanical CAD workflows.",
        ("aet-performance", "aet-refactoring", "aet-hardware-debugging", "aet-cad-design"),
    ),
}


def json_text(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def expected_files(root=ROOT, overrides=None):
    """Return exact text files; overrides are used only by the upgrade packager."""
    root = Path(root)
    overrides = overrides or {}

    def read(path):
        if path in overrides:
            return overrides[path]
        return (root / path).read_text(encoding="utf-8")

    version = tomllib.loads(read("pyproject.toml"))["project"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("plugin version must be a three-part release version")
    names = [name for _, skills in BUNDLES.values() for name in skills]
    if len(names) != len(set(names)):
        raise ValueError("duplicate skill across bundles")
    files = {}
    for client in CLIENTS:
        entries = []
        for name, (description, skills) in BUNDLES.items():
            base = f"plugins/{client}/{name}"
            manifest = {"name": name, "version": version, "description": description}
            if client == "claude-code":
                files[f"{base}/.claude-plugin/plugin.json"] = json_text({
                    **manifest, "author": {"name": "nejcropic"}, "repository": REPO, "license": "MIT",
                })
                entries.append({"name": name, "source": f"./{base}", "description": description})
            else:
                files[f"{base}/plugin.json"] = json_text({
                    "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **manifest,
                })
                files[f"{base}/.codex-plugin/plugin.json"] = json_text({**manifest, "skills": "./skills/"})
                entries.append({"name": name, "source": {"source": "local", "path": f"./{base}"},
                                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                                "category": "Productivity"})
            files[f"{base}/LICENSE"] = read("LICENSE")
            for skill in skills:
                source = f"skills/{skill}/SKILL.md"
                directory = root / "skills" / skill
                if directory.is_symlink():
                    raise ValueError(f"symlinked skill directory: {directory}")
                if directory.exists():
                    # v0.7 skills are self-contained single-file workflows. Fail instead of
                    # silently dropping a resource added by a future maintainer.
                    for item in directory.iterdir():
                        if item.name != "SKILL.md" or item.is_symlink():
                            raise ValueError(f"unsupported skill resource: {item}")
                files[f"{base}/{source}"] = read(source)
        if client == "claude-code":
            files[".claude-plugin/marketplace.json"] = json_text({
                "name": MARKETPLACE, "owner": {"name": "nejcropic"}, "plugins": entries,
            })
        else:
            files[".agents/plugins/marketplace.json"] = json_text({
                "name": MARKETPLACE, "interface": {"displayName": "AI Engineering Toolkit"}, "plugins": entries,
            })
    return files


def unexpected_files(root, expected):
    extras = []
    for client in CLIENTS:
        base = root / "plugins" / client
        if base.is_symlink():
            extras.append(base.relative_to(root).as_posix())
        elif base.exists():
            for item in base.rglob("*"):
                if item.is_symlink() or (item.is_file() and item.relative_to(root).as_posix() not in expected):
                    extras.append(item.relative_to(root).as_posix())
    return sorted(set(extras))


def symlink_in_path(root, path):
    for item in (root / path, *(root / path).parents):
        if item == root:
            break
        if item.is_symlink():
            return item
    return None


def drift(root=ROOT):
    root = Path(root)
    expected = expected_files(root)
    stale = []
    for path, content in expected.items():
        file = root / path
        if symlink_in_path(root, path) or not file.is_file() or file.read_text(encoding="utf-8") != content:
            stale.append(path)
    return sorted(set(stale + unexpected_files(root, expected)))


def render(root=ROOT):
    root = Path(root)
    expected = expected_files(root)
    extras = unexpected_files(root, expected)
    if extras:
        raise ValueError("unexpected plugin files; review and remove manually: " + ", ".join(extras))
    # Do not write through symlinked directories or files.
    for path in expected:
        link = symlink_in_path(root, path)
        if link is not None:
            raise ValueError(f"symlink in generated path: {link}")
    for path, content in expected.items():
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="read-only drift and unexpected-file check")
    args = parser.parse_args()
    try:
        if args.check:
            stale = drift()
            for path in stale:
                print(f"stale or unexpected plugin file: {path}")
            if not stale:
                print("PASS: generated plugins and marketplaces match canonical sources")
            return int(bool(stale))
        render()
        print("Rendered plugin packages and marketplaces")
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
