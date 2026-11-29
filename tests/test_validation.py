from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.validate import ROOT, definition, frontmatter, link_errors, solidcraft_instruction_errors, validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def file(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_repository_passes(self):
        self.assertEqual(validate(ROOT), [])

    def test_solidcraft_instruction_limit(self):
        path = self.file("SOLIDCRAFT.md", "a" * 4000)
        self.assertEqual(solidcraft_instruction_errors(path), [])
        path.write_text("a" * 4001, encoding="utf-8")
        self.assertTrue(solidcraft_instruction_errors(path))
        path.write_text(" ", encoding="utf-8")
        self.assertTrue(solidcraft_instruction_errors(path))

    def test_missing_required_files(self):
        self.assertIn("missing required file: README.md", validate(self.root))

    def test_local_links_and_reference_links(self):
        self.file("target with space.md", "# Target")
        path = self.file("docs/source.md", "[good](../target%20with%20space.md)\n\n[bad][ref]\n\n[ref]: absent.md\n\n[remote](https://example.com)\n\n```md\n[example](missing.md)\n```\n")
        self.assertEqual(list(link_errors(path, self.root)), ["broken or out-of-tree local link: absent.md"])

    def test_out_of_tree_link(self):
        path = self.file("source.md", "[outside](../)")
        self.assertEqual(len(list(link_errors(path, self.root))), 1)

    def test_duplicate_yaml_key(self):
        path = self.file("agent.md", "---\nname: one\nname: two\n---\nBody\n")
        with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
            frontmatter(path)

    def test_empty_instruction_body(self):
        path = self.file("agent.md", "---\nname: one\n---\n")
        with self.assertRaises(ValueError):
            frontmatter(path)

    def test_duplicate_and_mismatched_names(self):
        data = {"name": "aet-test", "description": "Test agent"}
        seen = set()
        definition(data, "aet-test", seen)
        with self.assertRaisesRegex(ValueError, "duplicate name"):
            definition(data, "aet-test", seen)
        with self.assertRaisesRegex(ValueError, "invalid name"):
            definition(data, "aet-other", set())

    def test_invalid_toml_and_yaml_are_detected(self):
        shutil.copytree(ROOT / "integrations", self.root / "integrations")
        self.file("integrations/codex/agents/aet-explorer.toml", 'name = [')
        self.file("integrations/claude-code/agents/aet-explorer.md", "---\nname: [\n---\nBody\n")
        errors = validate(self.root)
        self.assertTrue(any("integrations" in e and "aet-explorer.toml" in e for e in errors), errors)
        self.assertTrue(any("integrations" in e and "aet-explorer.md" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
