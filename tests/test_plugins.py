import json
import shutil
import tomllib

import pytest

from scripts.build_plugins import BUNDLES, CLIENTS, ROOT, drift, expected_files, render


@pytest.fixture
def source(tmp_path):
    for name in ("pyproject.toml", "LICENSE"):
        shutil.copyfile(ROOT / name, tmp_path / name)
    shutil.copytree(ROOT / "skills", tmp_path / "skills")
    return tmp_path


def test_repository_plugins_current():
    assert drift(ROOT) == []


def test_native_manifests_and_disjoint_bundles(source):
    render(source)
    assert drift(source) == []
    version = tomllib.loads((source / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    seen = set()
    for name, (_, skills) in BUNDLES.items():
        assert not seen.intersection(skills)
        seen.update(skills)
        for client in CLIENTS:
            base = source / "plugins" / client / name
            manifest = base / (".claude-plugin/plugin.json" if client == "claude-code" else "plugin.json")
            data = json.loads(manifest.read_text(encoding="utf-8"))
            assert data["name"] == name and data["version"] == version
            assert not {"hooks", "mcpServers", "agents"}.intersection(data)
            assert {p.parent.name for p in (base / "skills").glob("*/SKILL.md")} == set(skills)
            for skill in skills:
                assert (base / "skills" / skill / "SKILL.md").read_bytes() == (source / "skills" / skill / "SKILL.md").read_text(encoding="utf-8").encode()
    for market in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        entries = json.loads((source / market).read_text(encoding="utf-8"))["plugins"]
        assert {e["name"] for e in entries} == set(BUNDLES)
        for e in entries:
            path = e["source"] if isinstance(e["source"], str) else e["source"]["path"]
            assert path.startswith("./") and (source / path).is_dir()
            assert (source / path).resolve().is_relative_to(source.resolve())


def test_builder_deterministic_and_drift(source):
    render(source)
    first = expected_files(source)
    render(source)
    assert expected_files(source) == first
    file = source / "skills/aet-debugging/SKILL.md"
    file.write_text(file.read_text(encoding="utf-8") + "\nNew instruction\n", encoding="utf-8")
    stale = drift(source)
    assert len(stale) == 2 and all(p.endswith("aet-debugging/SKILL.md") for p in stale)
    render(source)
    assert drift(source) == []
    extra = source / "plugins/codex/aet/unexpected.txt"
    extra.write_text("don't delete", encoding="utf-8")
    assert extra.relative_to(source).as_posix() in drift(source)
    with pytest.raises(ValueError, match="unexpected plugin files"):
        render(source)
    assert extra.read_text(encoding="utf-8") == "don't delete"


def test_missing_generated_file(source):
    render(source)
    (source / ".agents/plugins/marketplace.json").unlink()
    assert ".agents/plugins/marketplace.json" in drift(source)


def test_builder_rejects_unsupported_skill_resource(source):
    (source / "skills/aet-debugging/resource.txt").write_text("resource", encoding="utf-8")
    with pytest.raises(ValueError, match="unsupported skill resource"):
        render(source)


def test_adaptive_profile_defaults_match_canonical_data():
    data = json.loads((ROOT / "core/profiles/profiles.json").read_text(encoding="utf-8"))["profiles"]
    skill = (ROOT / "skills/aet-adaptive-task/SKILL.md").read_text(encoding="utf-8")
    for name, p in data.items():
        expected = f"| {name.title()} | {p['routine_tier']} / {p['complex_tier']} | {p['max_workers']} | {p['context_target_pct']}% | {p['checkpoint_attempts']} |"
        assert expected in skill


def test_builder_rejects_symlinked_marketplace_parent(source, tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    try:
        (source / ".agents").symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("symlink unavailable on this platform")
    assert ".agents/plugins/marketplace.json" in drift(source)
    with pytest.raises(ValueError, match="symlink"):
        render(source)
    assert not list(outside.iterdir())
