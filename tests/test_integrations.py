import json
import shutil
import tomllib

import pytest
import yaml

from scripts.render_integrations import ROOT, drift, expected_files


ROLES = json.loads((ROOT / 'integrations/models.json').read_text(encoding='utf-8'))['roles']


def test_generated_files_match_sources():
    assert drift() == []
    outputs = dict(expected_files())
    assert len(outputs) == 12
    assert outputs['integrations/codex/AGENTS.md'] == outputs['integrations/claude-code/CLAUDE.md']


@pytest.mark.parametrize('name, role', ROLES.items(), ids=ROLES)
def test_role_semantics_preserved_between_clients(name, role):
    codex_path = ROOT / f'integrations/codex/agents/{name}.toml'
    claude_path = ROOT / f'integrations/claude-code/agents/{name}.md'
    codex = tomllib.loads(codex_path.read_text(encoding='utf-8'))
    _, header, body = claude_path.read_text(encoding='utf-8').split('---', 2)
    claude = yaml.safe_load(header)
    assert codex['name'] == claude['name']
    assert codex['description'] == claude['description']
    assert codex['developer_instructions'].strip() == body.strip()
    for key, value in role['codex'].items():
        assert codex[key] == value
    for key, value in role['claude-code'].items():
        assert claude[key] == value


def test_drift_detected_without_modification(tmp_path):
    for folder in ('core', 'agents', 'integrations'):
        shutil.copytree(ROOT / folder, tmp_path / folder)
    path = tmp_path / 'integrations/codex/AGENTS.md'
    path.write_text('local change\n', encoding='utf-8')
    (tmp_path / 'integrations/claude-code/agents/aet-tester.md').unlink()
    assert set(drift(tmp_path)) == {
        'integrations/codex/AGENTS.md',
        'integrations/claude-code/agents/aet-tester.md',
    }
    assert path.read_text(encoding='utf-8') == 'local change\n'


def test_capabilities_are_explicitly_unverified():
    config = json.loads((ROOT / 'integrations/capabilities.json').read_text(encoding='utf-8'))
    assert config['schema_version'] == 1
    assert set(config['clients']) == {'codex', 'claude-code', 'solidcraft'}
    assert all(client['live_tested'] is False for client in config['clients'].values())


def test_no_numbered_top_level_modules():
    assert not [p.name for p in ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit() and p.name[2:3] == '-']
