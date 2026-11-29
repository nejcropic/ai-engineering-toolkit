import json
from pathlib import Path
import shutil
import tempfile
import tomllib
import unittest

import yaml

from scripts.render_integrations import ROOT, drift, expected_files


class IntegrationTests(unittest.TestCase):
    def test_generated_files_match_sources(self):
        self.assertEqual(drift(), [])
        outputs = dict(expected_files())
        self.assertEqual(len(outputs), 12)
        self.assertEqual(outputs['integrations/codex/AGENTS.md'],
                         outputs['integrations/claude-code/CLAUDE.md'])

    def test_role_semantics_preserved_between_clients(self):
        config = json.loads((ROOT / 'integrations/models.json').read_text())
        for name, role in config['roles'].items():
            with self.subTest(role=name):
                codex = tomllib.loads((ROOT / f'integrations/codex/agents/{name}.toml').read_text())
                _, header, body = (ROOT / f'integrations/claude-code/agents/{name}.md').read_text().split('---', 2)
                claude = yaml.safe_load(header)
                self.assertEqual(codex['name'], claude['name'])
                self.assertEqual(codex['description'], claude['description'])
                self.assertEqual(codex['developer_instructions'].strip(), body.strip())
                for key, value in role['codex'].items():
                    self.assertEqual(codex[key], value)
                for key, value in role['claude-code'].items():
                    self.assertEqual(claude[key], value)

    def test_drift_detected_without_modification(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for folder in ('core', 'agents', 'integrations'):
                shutil.copytree(ROOT / folder, root / folder)
            path = root / 'integrations/codex/AGENTS.md'
            path.write_text('local change\n', encoding='utf-8')
            (root / 'integrations/claude-code/agents/aet-tester.md').unlink()
            self.assertEqual(set(drift(root)), {'integrations/codex/AGENTS.md', 'integrations/claude-code/agents/aet-tester.md'})
            self.assertEqual(path.read_text(), 'local change\n')

    def test_capabilities_are_explicitly_unverified(self):
        config = json.loads((ROOT / 'integrations/capabilities.json').read_text())
        self.assertEqual(config['schema_version'], 1)
        self.assertEqual(set(config['clients']), {'codex', 'claude-code', 'solidcraft'})
        self.assertTrue(all(client['live_tested'] is False for client in config['clients'].values()))

    def test_no_numbered_top_level_modules(self):
        self.assertFalse([p.name for p in ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit() and p.name[2:3] == '-'])
