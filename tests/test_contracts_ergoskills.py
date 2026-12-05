"""Verify the portable skill catalog contract."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from ergoskills.contracts import validate_catalog


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL = json.loads((REPO_ROOT / "packages" / "science" / "skill.json").read_text(encoding="utf-8"))


class SkillContractTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.first = self.create_skill("alpha")
        self.second = self.create_skill("beta")

    def create_skill(self, name):
        path = self.root / name / "SKILL.md"
        path.parent.mkdir()
        path.write_text(f"---\nname: {name}\ndescription: Example skill\n---\n", encoding="utf-8")
        return {
            **deepcopy(SKILL),
            "id": f"ergoskills.example.{name}",
            "version": "1.2.0",
            "requires": [],
            "entrypoint": f"{name}/SKILL.md",
        }

    def issues(self, *contracts, api="0.1.0"):
        return validate_catalog(self.root, list(contracts), api)

    def codes(self, *contracts, api="0.1.0"):
        return {issue["code"] for issue in self.issues(*contracts, api=api)}

    def test_frontmatter_is_canonical(self):
        self.assertEqual(self.issues(self.first, self.second), [])
        path = self.root / self.first["entrypoint"]
        path.write_text("---\nname: alpha\nname: other\ndescription: Example\n---\n", encoding="utf-8")
        self.assertIn("ENTRYPOINT_INVALID", self.codes(self.first))
        self.assertIn("SCHEMA_INVALID", self.codes({**self.first, "name": "other"}))

    def test_non_text_frontmatter_key_is_a_catalog_issue(self):
        path = self.root / self.first["entrypoint"]
        path.write_text("---\n!!binary name: alpha\ndescription: Example\n---\n", encoding="utf-8")
        self.assertIn("ENTRYPOINT_INVALID", self.codes(self.first))

    def test_duplicate_names_and_ids_rejected(self):
        duplicate = {**self.first, "entrypoint": self.second["entrypoint"]}
        self.assertIn("DUPLICATE_ID", self.codes(self.first, duplicate))
        duplicate = {**self.second, "entrypoint": self.first["entrypoint"]}
        self.assertIn("DUPLICATE_NAME", self.codes(self.first, duplicate))

    def test_missing_and_incompatible_mandatory_dependencies(self):
        dependency = {
            "id": self.second["id"],
            "version": {"min_inclusive": "1.2.0", "max_exclusive": "2.0.0"},
        }
        first = {**self.first, "requires": [dependency]}
        self.assertIn("DEPENDENCY_MISSING", self.codes(first))
        self.assertEqual(self.issues(first, self.second), [])
        for version in ["1.1.9", "2.0.0"]:
            with self.subTest(version=version):
                self.assertIn("DEPENDENCY_VERSION", self.codes(first, {**self.second, "version": version}))
        self.assertEqual(self.issues(first, {**self.second, "version": "1.10.0"}), [])

    def test_dependency_cycle_rejected(self):
        skills = [self.first, self.second, self.create_skill("gamma")]
        for skill, dependency in zip(skills, skills[1:] + skills[:1]):
            skill["requires"] = [{"id": dependency["id"], "version": dependency["version"]}]
        issues = self.issues(*skills)
        self.assertEqual([issue["code"] for issue in issues], ["DEPENDENCY_CYCLE"])
        self.assertIn("ergoskills.example.alpha -> ergoskills.example.beta -> ergoskills.example.gamma", issues[0]["message"])

    def test_optional_dependency_has_a_fallback(self):
        first = {**self.first, "optional": [{"id": self.second["id"], "version": "2.0.0"}]}
        self.assertIn("SCHEMA_INVALID", self.codes(first))
        first["optional"][0]["fallback"] = "Read the local example."
        self.assertEqual(self.issues(first), [])
        self.assertEqual(self.issues(first, self.second), [])
        first["optional"][0]["version"] = {"min_inclusive": "2.0.0", "max_exclusive": "1.0.0"}
        self.assertIn("DEPENDENCY_VERSION", self.codes(first))

    def test_virtual_core_api_dependency(self):
        first = {**self.first, "requires": [{"id": "ergoskills.core-api", "version": "0.1.0"}]}
        self.assertEqual(self.issues(first), [])
        self.assertIn("DEPENDENCY_VERSION", self.codes(first, api="0.2.0"))
        self.assertIn("SCHEMA_INVALID", self.codes(first, api="0.1.0-rc.1"))
        self.assertIn("SCHEMA_INVALID", self.codes({**self.first, "id": "ergoskills.core-api"}))

    def test_unsafe_and_missing_entrypoints_are_rejected(self):
        for entrypoint in ["../SKILL.md", "C:/SKILL.md", "nul/SKILL.md", "alpha/SKILL.md.", "alpha//SKILL.md"]:
            with self.subTest(entrypoint=entrypoint):
                self.assertIn("ENTRYPOINT_INVALID", self.codes({**self.first, "entrypoint": entrypoint}))
        self.assertIn("ENTRYPOINT_MISSING", self.codes({**self.first, "entrypoint": "missing/SKILL.md"}))

    def test_cli_reports_validation_errors_and_unparseable_input(self):
        catalog = self.root / "catalog.json"
        for contents, status in [(json.dumps([self.first]), 0), ("[null]", 1), ("[", 2)]:
            with self.subTest(contents=contents):
                catalog.write_text(contents, encoding="utf-8")
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "ergoskills.contracts",
                     "--repo-root", str(self.root), "--core-api-version", "0.1.0", str(catalog)],
                    cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", timeout=30,
                )
                self.assertEqual(result.returncode, status, result.stderr)
                self.assertEqual(json.loads(result.stdout)["valid"], status == 0)
