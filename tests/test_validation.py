import shutil

import pytest

from scripts.validate import ROOT, definition, frontmatter, link_errors, markdown_files, solidcraft_instruction_errors, validate


def test_repository_passes():
    assert validate(ROOT) == []


def test_solidcraft_instruction_limit(tmp_path):
    path = tmp_path / "SOLIDCRAFT.md"
    path.write_text("a" * 4000, encoding="utf-8")
    assert solidcraft_instruction_errors(path) == []


@pytest.mark.parametrize("contents", ["a" * 4001, " "], ids=["too-long", "blank"])
def test_invalid_solidcraft_instructions(tmp_path, contents):
    path = tmp_path / "SOLIDCRAFT.md"
    path.write_text(contents, encoding="utf-8")
    assert solidcraft_instruction_errors(path)


def test_missing_required_files(tmp_path):
    assert "missing required file: README.md" in validate(tmp_path)


def test_local_links_and_reference_links(tmp_path):
    (tmp_path / "target with space.md").write_text("# Target", encoding="utf-8")
    path = tmp_path / "docs/source.md"
    path.parent.mkdir()
    path.write_text(
        "[good](../target%20with%20space.md)\n\n[bad][ref]\n\n[ref]: absent.md\n\n"
        "[remote](https://example.com)\n\n```md\n[example](missing.md)\n```\n",
        encoding="utf-8",
    )
    assert list(link_errors(path, tmp_path)) == ["broken or out-of-tree local link: absent.md"]


def test_out_of_tree_link(tmp_path):
    path = tmp_path / "source.md"
    path.write_text("[outside](../)", encoding="utf-8")
    assert len(list(link_errors(path, tmp_path))) == 1


def test_markdown_discovery_prunes_ignored_directories_at_every_depth(tmp_path):
    ignored = (".pytest-tmp", ".pytest_cache", ".venv", ".git", "__pycache__")
    for name in ignored:
        path = tmp_path / "nested" / name / "deeper" / "broken.md"
        path.parent.mkdir(parents=True)
        path.write_text("[broken](missing.md)", encoding="utf-8")

    assert list(markdown_files(tmp_path)) == []


def test_duplicate_yaml_key(tmp_path):
    path = tmp_path / "agent.md"
    path.write_text("---\nname: one\nname: two\n---\nBody\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate YAML key"):
        frontmatter(path)


def test_empty_instruction_body(tmp_path):
    path = tmp_path / "agent.md"
    path.write_text("---\nname: one\n---\n", encoding="utf-8")
    with pytest.raises(ValueError):
        frontmatter(path)


def test_duplicate_and_mismatched_names():
    data = {"name": "aet-test", "description": "Test agent"}
    seen = set()
    definition(data, "aet-test", seen)
    with pytest.raises(ValueError, match="duplicate name"):
        definition(data, "aet-test", seen)
    with pytest.raises(ValueError, match="invalid name"):
        definition(data, "aet-other", set())


def test_invalid_toml_and_yaml_are_detected(tmp_path):
    shutil.copytree(ROOT / "integrations", tmp_path / "integrations")
    (tmp_path / "integrations/codex/agents/aet-explorer.toml").write_text("name = [", encoding="utf-8")
    (tmp_path / "integrations/claude-code/agents/aet-explorer.md").write_text(
        "---\nname: [\n---\nBody\n", encoding="utf-8"
    )
    errors = validate(tmp_path)
    assert any("integrations" in error and "aet-explorer.toml" in error for error in errors), errors
    assert any("integrations" in error and "aet-explorer.md" in error for error in errors), errors
