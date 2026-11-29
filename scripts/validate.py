"""Offline static checks for the toolkit; does not invoke AI clients."""
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "LICENSE", "QUICKSTART.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "COMPATIBILITY.md", "BENCHMARKS.md", "AGENTS.md", "CLAUDE.md",
    "01-global/AGENTS.md", "01-global/CLAUDE.md", "01-global/PERSONAL_INSTRUCTIONS.md",
    "02-project-setup/NEW_PROJECT.md", "02-project-setup/EXISTING_PROJECT.md",
    "02-project-setup/OPTIMIZE_AI_SETUP.md", "02-project-setup/AUDIT_AI_SETUP.md",
    "03-templates/TASK.md", "03-templates/HANDOFF.md", "03-templates/PLAN.md",
    "03-templates/PROJECT_CONTEXT.md", "03-templates/PROJECT_INSTRUCTIONS.md",
    "06-agents/README.md", "07-skills/README.md", "08-engineering-domains/README.md",
    "09-ai-environment/README.md", "10-start-here/README.md",
    "11-benchmarks/README.md", "11-benchmarks/TASKS.md", "11-benchmarks/results.csv",
    "11-benchmarks/evaluator/check.py", "11-benchmarks/evaluator/telemetry_checks.py",
    ".github/workflows/validate.yml", "requirements-dev.txt",
)
REQUIRED += tuple(
    f"{directory}/{name}.md"
    for directory, names in {
        "04-prompts": "ARCHITECTURE CODE_REVIEW DOCUMENTATION FIX_BUG IMPLEMENT_FEATURE PERFORMANCE REFACTOR TECHNICAL_RESEARCH TESTING",
        "05-guides": "AGENTS_AND_SKILLS CONTEXT_MANAGEMENT MODEL_SELECTION TOKEN_OPTIMIZATION USAGE_BENCHMARKING WORKFLOW",
        "08-engineering-domains": "CONTROL_SYSTEMS ELECTRONICS EMBEDDED MEASUREMENT PYTHON QT_GUI RUST SIGNAL_PROCESSING",
        "09-ai-environment": "AUDIT_CLAUDE AUDIT_CODEX OPTIMIZE_CLAUDE OPTIMIZE_CODEX",
        "10-start-here": "START_EMBEDDED_PROJECT START_ENVIRONMENT_AUDIT START_EXISTING_PROJECT START_MEASUREMENT_CONTROL_PROJECT START_NEW_PROJECT START_OPTIMIZE_PROJECT START_PYTHON_GUI_PROJECT START_TASK",
    }.items()
    for name in names.split()
)
REQUIRED += tuple(f"11-benchmarks/fixture/{name}.py" for name in ("conversion", "filters", "metrics", "test_smoke"))
REQUIRED += tuple(f"11-benchmarks/multifile/telemetry/{name}.py" for name in ("__init__", "decoder", "calibration", "pipeline", "export", "units"))
REQUIRED += ("11-benchmarks/multifile/test_smoke.py", "scripts/validate.py", "tests/test_evaluator.py", "tests/test_validation.py")
ROLES = {"architect", "explorer", "implementer", "reviewer", "tester"}
SKILLS = {"code-review", "debugging", "handoff", "hardware-debugging", "performance", "project-onboarding", "refactoring"}
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f"duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def frontmatter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("missing YAML frontmatter")
    end = lines.index("---", 1)
    data = yaml.load("\n".join(lines[1:end]), Loader=UniqueKeyLoader)
    if not isinstance(data, dict) or not any(line.strip() for line in lines[end + 1:]):
        raise ValueError("expected mapping and nonempty instruction body")
    return data


def nonempty(data, key):
    if not isinstance(data.get(key), str) or not data[key].strip():
        raise ValueError(f"missing or invalid {key}")


def definition(data, expected, seen):
    for key in ("name", "description"):
        nonempty(data, key)
    name = data["name"]
    if not NAME.fullmatch(name) or len(name) > 64 or name != expected:
        raise ValueError(f"invalid name {name!r}; expected {expected!r}")
    if len(data["description"]) > 1024:
        raise ValueError("description exceeds 1024 characters")
    if name in seen:
        raise ValueError(f"duplicate name: {name}")
    seen.add(name)


def link_targets(text):
    parser = MarkdownIt("commonmark")
    for token in parser.parse(text):
        for child in token.children or []:
            if child.type in ("link_open", "image"):
                yield child.attrGet("href" if child.type == "link_open" else "src")


def link_errors(path, root):
    """Check local path targets (not remote URLs or fragment/heading existence)."""
    for target in link_targets(path.read_text(encoding="utf-8")):
        if not target:
            continue
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        relative = unquote(parsed.path)
        destination = (root / relative.lstrip("/") if relative.startswith("/") else path.parent / relative).resolve()
        if not destination.is_relative_to(root.resolve()) or not destination.exists():
            yield f"broken or out-of-tree local link: {target}"


def validate(root=ROOT):
    errors = []
    for item in REQUIRED:
        if not (root / item).is_file():
            errors.append(f"missing required file: {item}")
    for file in sorted(root.rglob("*.md")):
        if ".git" in file.relative_to(root).parts:
            continue
        errors.extend(f"{file.relative_to(root)}: {error}" for error in link_errors(file, root))
    for platform, ext in (("codex", "toml"), ("claude", "md")):
        seen = set()
        files = sorted((root / "06-agents" / platform).glob(f"*.{ext}"))
        for path in files:
            try:
                data = tomllib.loads(path.read_text(encoding="utf-8")) if platform == "codex" else frontmatter(path)
                definition(data, path.stem, seen)
                nonempty(data, "model")
                if platform == "codex":
                    nonempty(data, "developer_instructions")
                    nonempty(data, "model_reasoning_effort")
                elif "tools" in data:
                    nonempty(data, "tools")
            except (ValueError, TypeError, yaml.YAMLError) as exc:
                errors.append(f"{path.relative_to(root)}: {exc}")
        missing = {f"aet-{role}" for role in ROLES} - seen
        if missing:
            errors.append(f"{platform}: missing agent roles {sorted(missing)}")
    seen = set()
    for folder in sorted((root / "07-skills").glob("aet-*")):
        path = folder / "SKILL.md"
        try:
            definition(frontmatter(path), folder.name, seen)
        except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
    missing = {f"aet-{skill}" for skill in SKILLS} - seen
    if missing:
        errors.append(f"missing skills: {sorted(missing)}")
    return errors


if __name__ == "__main__":
    errors = validate()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)
    print("PASS: local links, required files, agent TOML/YAML and skill structure")
