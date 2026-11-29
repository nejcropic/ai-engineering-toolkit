"""Render checked-in native files from canonical sources; never install them."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def expected_files(root=ROOT):
    config = json.loads((root / "integrations/models.json").read_text(encoding="utf-8"))
    if config["schema_version"] != 1:
        raise ValueError("unsupported model configuration schema")
    global_rules = (root / "core/instructions/ENGINEERING.md").read_text(encoding="utf-8")
    yield "integrations/codex/AGENTS.md", global_rules
    yield "integrations/claude-code/CLAUDE.md", global_rules
    for name, role in sorted(config["roles"].items()):
        if not name.startswith("aet-") or not name[4:].replace("-", "").isalnum() or not name.isascii():
            raise ValueError(f"invalid role name: {name}")
        body = (root / "agents/roles" / f"{name}.md").read_text(encoding="utf-8").strip()
        # JSON string literals are valid TOML/YAML for the supported scalar fields.
        meta = {"name": name, "description": role["description"]}
        codex = {**meta, **role["codex"], "developer_instructions": body + "\n"}
        yield f"integrations/codex/agents/{name}.toml", "".join(f"{k} = {json.dumps(v, ensure_ascii=False)}\n" for k, v in codex.items())
        claude = {**meta, **role["claude-code"]}
        header = "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in claude.items())
        yield f"integrations/claude-code/agents/{name}.md", f"---\n{header}---\n\n{body}\n"


def drift(root=ROOT):
    return [path for path, content in expected_files(root)
            if not (root / path).is_file() or (root / path).read_text(encoding="utf-8") != content]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()
    if args.check:
        stale = drift()
        for path in stale:
            print(f"stale generated file: {path}")
        return int(bool(stale))
    for path, content in expected_files():
        dest = ROOT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
