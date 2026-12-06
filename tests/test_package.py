"""Check package interfaces and resources, not scientific instruction wording."""

import json
from pathlib import Path
import re
import unittest

from jsonschema import Draft202012Validator
import yaml


ROOT = Path(__file__).resolve().parents[1]
SCIENCE = ROOT / "packages" / "science"


class PackageTests(unittest.TestCase):
    def test_schema(self):
        Draft202012Validator.check_schema(json.loads(
            (SCIENCE / "schemas/claims.schema.json").read_text(encoding="utf-8")
        ))

    def test_manifest_resources_and_version(self):
        manifest = json.loads((SCIENCE / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], (SCIENCE / "VERSION").read_text().strip())
        paths = [manifest["entrypoint"]] + list(manifest["validation"].values())
        for key in ("core_modules", "validation_modules", "domain_modules", "tests", "ci"):
            paths.extend(manifest[key])
        for path in paths:
            with self.subTest(path=path):
                self.assertTrue((SCIENCE / path).is_file())

    def test_skill_frontmatter(self):
        content = (SCIENCE / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        metadata = yaml.safe_load(content.split("---", 2)[1])
        manifest = json.loads((SCIENCE / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["name"], manifest["name"])
        self.assertIsInstance(metadata["description"], str)
        self.assertTrue(metadata["description"].strip())

    def test_local_markdown_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for target in re.findall(r"\]\(([^\s)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(file=path.name, target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_entrypoint_module_paths(self):
        content = (SCIENCE / "SKILL.md").read_text(encoding="utf-8")
        for target in set(re.findall(r"modules/[a-z_]+\.md", content)):
            with self.subTest(target=target):
                self.assertTrue((SCIENCE / target).is_file())


if __name__ == "__main__":
    unittest.main()
