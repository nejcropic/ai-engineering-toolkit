import json
from pathlib import Path

import pytest

from scripts.install import manage, STATE, LOCK


@pytest.fixture
def source(tmp_path):
    root = tmp_path / "source"
    p = root / "integrations/codex/agents/aet-explorer.toml"
    p.parent.mkdir(parents=True)
    p.write_bytes(b'original\n')
    skill = root / "skills/aet-debugging/SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_bytes(b'---\nname: aet-debugging\n---\nBody\n')
    return root


def agent(action, dest, source, apply=False):
    return manage(action, "codex", "agents", "aet-explorer", dest, apply=apply, source_root=source)


def test_dry_run_does_not_create_destination(tmp_path, source):
    dest = tmp_path / "missing"
    assert "DRY RUN" in agent("install", dest, source)
    assert not dest.exists()


def test_install_update_uninstall_preserves_unrelated_and_backups(tmp_path, source):
    dest = tmp_path / "dest"
    agent("install", dest, source, True)
    target = dest / "aet-explorer.toml"
    unrelated = dest / "other.toml"
    unrelated.write_bytes(b'user')
    assert target.read_bytes() == b'original\n'
    assert "Unchanged" in agent("update", dest, source, True)
    assert not (dest / ".aet-backups").exists()
    (source / "integrations/codex/agents/aet-explorer.toml").write_bytes(b'changed\n')
    agent("update", dest, source, True)
    assert target.read_bytes() == b'changed\n'
    agent("uninstall", dest, source, True)
    assert not target.exists() and unrelated.read_bytes() == b'user'
    assert json.loads((dest / STATE).read_text())["files"] == {}
    assert sorted(p.read_bytes() for p in (dest / ".aet-backups").glob("*/component.bak")) == [b'changed\n', b'original\n']
    assert not (dest / LOCK).exists()


def test_refuses_unmanaged_and_locally_modified(tmp_path, source):
    dest = tmp_path / "dest"
    dest.mkdir()
    target = dest / "aet-explorer.toml"
    target.write_bytes(b'user')
    with pytest.raises(ValueError, match="already exists"):
        agent("install", dest, source, True)
    with pytest.raises(ValueError, match="not managed"):
        agent("uninstall", dest, source, True)
    assert target.read_bytes() == b'user'
    target.unlink()
    agent("install", dest, source, True)
    target.write_bytes(b'local edits')
    for action in ("update", "uninstall"):
        with pytest.raises(ValueError, match="locally modified"):
            agent(action, dest, source, True)
    assert target.read_bytes() == b'local edits'


def test_rejects_invalid_name_and_existing_skill_directory(tmp_path, source):
    dest = tmp_path / "dest"
    with pytest.raises(ValueError, match="component name"):
        manage("install", "codex", "skills", "../other", dest, source_root=source)
    existing = dest / "aet-debugging/reference.txt"
    existing.parent.mkdir(parents=True)
    existing.write_bytes(b'user')
    with pytest.raises(ValueError, match="already exists"):
        manage("install", "codex", "skills", "aet-debugging", dest, apply=True, source_root=source)
    assert existing.read_bytes() == b'user'


def test_skill_lifecycle_and_state_does_not_discover_backup(tmp_path, source):
    dest = tmp_path / "dest"
    for action in ("install", "uninstall"):
        manage(action, "claude-code", "skills", "aet-debugging", dest, apply=True, source_root=source)
    assert list(dest.rglob("SKILL.md")) == []
    assert list(dest.rglob("component.bak"))


def test_refuses_symlink(tmp_path, source):
    dest = tmp_path / "dest"
    dest.mkdir()
    outside = tmp_path / "outside"
    outside.write_bytes(b'user')
    try:
        (dest / "aet-explorer.toml").symlink_to(outside)
    except OSError:
        pytest.skip("symlink unavailable on this platform")
    with pytest.raises(ValueError, match="symlink"):
        agent("install", dest, source, True)
    assert outside.read_bytes() == b'user'


def test_lock_refuses_concurrent_writer(tmp_path, source):
    dest = tmp_path / "dest"
    dest.mkdir()
    (dest / LOCK).write_bytes(b'lock')
    with pytest.raises(FileExistsError):
        agent("install", dest, source, True)
    assert (dest / LOCK).read_bytes() == b'lock'
    assert not (dest / "aet-explorer.toml").exists()
