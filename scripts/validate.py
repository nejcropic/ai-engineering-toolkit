"""Offline static checks for the toolkit; does not invoke AI clients."""
import os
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
    "ROADMAP.md", "SECURITY.md", "docs/ARCHITECTURE.md", "docs/MIGRATION_0.5.md",
    "core/instructions/ENGINEERING.md", "integrations/models.json", "integrations/capabilities.json",
    "scripts/render_integrations.py", "scripts/build_plugins.py", "scripts/install.py",
    "plugins/README.md", "docs/INSTALLATION.md", ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json",
    "tests/test_plugins.py", "tests/test_install.py", "prompts/auditing/AUDIT_CONFLICTS.md",
    "integrations/optional/superpowers/README.md", "integrations/optional/ponytail/README.md",
    "integrations/solidcraft/INSTRUCTIONS.md", "integrations/solidcraft/README.md", "integrations/solidcraft/DESIGN_PART.md",
    "integrations/solidcraft/EDIT_DESIGN.md", "integrations/solidcraft/VERIFY_DESIGN.md", "integrations/solidcraft/BENCHMARK.md",
    "integrations/codex/AGENTS.md", "integrations/claude-code/CLAUDE.md", "core/instructions/PERSONAL_INSTRUCTIONS.md",
    "prompts/project-setup/NEW_PROJECT.md", "prompts/project-setup/EXISTING_PROJECT.md",
    "prompts/project-setup/OPTIMIZE_AI_SETUP.md", "prompts/project-setup/AUDIT_AI_SETUP.md",
    "templates/TASK.md", "templates/HANDOFF.md", "templates/PLAN.md",
    "templates/PROJECT_CONTEXT.md", "templates/PROJECT_INSTRUCTIONS.md",
    "agents/README.md", "skills/README.md", "domains/README.md",
    "prompts/auditing/README.md", "prompts/start-here/README.md",
    "benchmarks/README.md", "benchmarks/TASKS.md", "benchmarks/results.csv",
    "benchmarks/evaluator/check.py", "benchmarks/evaluator/telemetry_checks.py",
    ".github/workflows/validate.yml", "pyproject.toml", "uv.lock", "validate.bat",
)
REQUIRED += tuple(
    f"{directory}/{name}.md"
    for directory, names in {
        "prompts/development": "ARCHITECTURE CODE_REVIEW DOCUMENTATION FIX_BUG IMPLEMENT_FEATURE PERFORMANCE REFACTOR TECHNICAL_RESEARCH TESTING",
        "docs/guides": "AGENTS_AND_SKILLS CONTEXT_MANAGEMENT MODEL_SELECTION TOKEN_OPTIMIZATION USAGE_BENCHMARKING WORKFLOW",
        "domains": "CONTROL_SYSTEMS ELECTRONICS EMBEDDED MEASUREMENT PYTHON QT_GUI RUST SIGNAL_PROCESSING MECHANICAL_CAD",
        "prompts/auditing": "AUDIT_CLAUDE AUDIT_CODEX OPTIMIZE_CLAUDE OPTIMIZE_CODEX AUDIT_SOLIDCRAFT OPTIMIZE_SOLIDCRAFT",
        "prompts/start-here": "START_EMBEDDED_PROJECT START_ENVIRONMENT_AUDIT START_EXISTING_PROJECT START_MEASUREMENT_CONTROL_PROJECT START_NEW_PROJECT START_OPTIMIZE_PROJECT START_PYTHON_GUI_PROJECT START_TASK START_SOLIDCRAFT_PROJECT",
    }.items()
    for name in names.split()
)
REQUIRED += tuple(f"benchmarks/fixture/{name}.py" for name in ("conversion", "filters", "metrics", "test_smoke"))
REQUIRED += tuple(f"benchmarks/multifile/telemetry/{name}.py" for name in ("__init__", "decoder", "calibration", "pipeline", "export", "units"))
REQUIRED += ("benchmarks/multifile/test_smoke.py", "scripts/validate.py", "tests/test_evaluator.py", "tests/test_validation.py")
ROLES = {"architect", "explorer", "implementer", "reviewer", "tester"}
SKILLS = {"adaptive-task", "audit", "cad-design", "code-review", "debugging", "handoff", "hardware-debugging", "performance", "project-onboarding", "refactoring"}
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
IGNORED_DIRECTORIES = {".pytest-tmp", ".pytest_cache", ".venv", ".git", "__pycache__"}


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


def markdown_files(root):
    for current, directories, files in os.walk(root):
        directories[:] = [name for name in directories if name not in IGNORED_DIRECTORIES]
        yield from (Path(current) / name for name in files if name.endswith(".md"))


def solidcraft_instruction_errors(path):
    if not path.is_file():
        return []  # Required-file validation reports this separately.
    text = path.read_text(encoding="utf-8")
    if not text.strip() or len(text) > 4000:
        return ["SolidCraft custom instructions must contain 1–4000 characters"]
    return []


def validate(root=ROOT):
    errors = solidcraft_instruction_errors(root / "integrations/solidcraft/INSTRUCTIONS.md")
    for item in REQUIRED:
        if not (root / item).is_file():
            errors.append(f"missing required file: {item}")
    for file in sorted(markdown_files(root)):
        errors.extend(f"{file.relative_to(root)}: {error}" for error in link_errors(file, root))
    for platform, ext in (("codex", "toml"), ("claude-code", "md")):
        seen = set()
        files = sorted((root / "integrations" / platform / "agents").glob(f"*.{ext}"))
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
    for folder in sorted((root / "skills").glob("aet-*")):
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
