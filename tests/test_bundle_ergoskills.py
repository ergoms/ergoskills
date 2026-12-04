"""Verify the assembled Science package at its public CLI and file boundaries."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIRECTORY = Path("skills/soviet-scientific-writing")
RECIPE = "ergoskills.build.json"
CONTRACT = "packages/science/skill.json"
RUNTIME_FILES = "packages/science/runtime-files.json"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


class BundleTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.scratch = Path(temporary.name)
        self.output = self.scratch / "bundle"

    def run_builder(self, source=REPO_ROOT, manifest_kind="portable"):
        return subprocess.run(
            [
                sys.executable, "-B", "-m", "adapters.codex.build",
                "--source", str(source), "--out", str(self.output),
                "--manifest-kind", manifest_kind,
            ],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )

    def build(self, manifest_kind="portable", source=REPO_ROOT):
        result = self.run_builder(source, manifest_kind)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def source_fixture(self):
        root = self.scratch / "source"
        runtime_files = read_json(REPO_ROOT / RUNTIME_FILES)["files"]
        for filename in [RECIPE, CONTRACT, RUNTIME_FILES, *runtime_files]:
            destination = root / filename
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / filename, destination)
        self.git(root, "init", "--quiet", "--template=")
        self.git(root, "add", ".")
        self.git(
            root, "-c", "user.name=ErgoSkills Test", "-c", "user.email=ergoskills@example.test",
            "commit", "--quiet", "--no-gpg-sign", "-m", "Create public source fixture",
        )
        return root

    def git(self, root, *args):
        return subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
            timeout=15,
        ).stdout.strip()

    def test_science_entry_and_runtime_paths(self):
        receipt = self.build()
        manifest = read_json(self.output / "plugin.json")
        self.assertEqual(manifest["name"], "ergoskills")
        self.assertEqual(manifest["version"], receipt["bundle_version"])
        self.assertNotIn("skills", manifest)
        self.assertFalse((self.output / ".codex-plugin" / "plugin.json").exists())
        self.assertEqual(receipt["manifest_kind"], "portable")
        self.assertEqual(receipt["source_revision"], self.git(REPO_ROOT, "rev-parse", "HEAD"))
        self.assertEqual([skill["name"] for skill in receipt["skills"]], ["soviet-scientific-writing"])
        root = self.output / SKILL_DIRECTORY
        science = read_json(REPO_ROOT / "manifest.json")
        required = {"SKILL.md", "LICENSE", "claims.yaml", "requirements.txt"}
        for group in ("core_modules", "validation_modules", "domain_modules"):
            required.update(science[group])
        required.update(science["validation"].values())
        packaged = {
            path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()
        }
        self.assertFalse(required - packaged, f"Missing Science resources: {required - packaged}")
        for path in sorted(packaged):
            with self.subTest(path=path):
                self.assertEqual((root / path).read_bytes(), (REPO_ROOT / path).read_bytes())

        by_path = {item["path"]: item["sha256"] for item in receipt["files"]}
        self.assertEqual(
            set(by_path),
            {item.relative_to(self.output).as_posix() for item in self.output.rglob("*") if item.is_file()},
        )
        for path, digest in by_path.items():
            self.assertEqual(hashlib.sha256((self.output / path).read_bytes()).hexdigest(), digest)

    def test_codex_compat_manifest_points_to_the_same_skill(self):
        receipt = self.build("codex-compat")
        manifest = read_json(self.output / ".codex-plugin" / "plugin.json")
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertEqual(receipt["manifest_kind"], "codex-compat")
        self.assertFalse((self.output / "plugin.json").exists())
        self.assertTrue((self.output / SKILL_DIRECTORY / "SKILL.md").is_file())

    def test_missing_or_escaping_resource_rejected(self):
        root = self.source_fixture()
        (self.scratch / "outside.md").write_text("outside\n", encoding="utf-8")
        allowlist = root / RUNTIME_FILES
        original = read_json(allowlist)["files"]
        for path, reason in [
            ("modules/not-distributed.md", "not a file"),
            ("../outside.md", "relative path"),
            ("C:/outside.md", "relative path"),
            ("SKILL.md.", "relative path"),
            ("SKILL.md ", "relative path"),
        ]:
            with self.subTest(path=path):
                allowlist.write_text(json.dumps({"files": [*original, path]}), encoding="utf-8")
                result = self.run_builder(root)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn(reason, result.stderr)
                self.assertFalse(self.output.exists())

    def test_source_copy_cli_contract(self):
        self.build()
        skill = self.output / SKILL_DIRECTORY
        invalid = self.scratch / "invalid.yaml"
        invalid.write_text("{}\n", encoding="utf-8")
        malformed = self.scratch / "malformed.yaml"
        malformed.write_text("claims: [\n", encoding="utf-8")
        for path, code in [
            (skill / "claims.yaml", 0), (invalid, 1), (malformed, 2),
        ]:
            with self.subTest(path=path.name):
                result = subprocess.run(
                    [
                        sys.executable, "-B", "scripts/validate_claims.py",
                        str(path), "--schema", "schemas/claims.schema.json", "--json",
                    ],
                    cwd=skill,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    timeout=30,
                )
                self.assertEqual(result.returncode, code, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(set(report), {"valid", "errors", "warnings", "claims"})
                self.assertEqual(report["valid"], code == 0)
                if code == 0:
                    self.assertEqual(report["claims"], 2)

    def test_public_bundle_omits_historical_fixtures(self):
        receipt = self.build()
        paths = {item["path"] for item in receipt["files"]}
        self.assertFalse(any("/tests/" in path or "/.git/" in path for path in paths))
        self.assertFalse(any(path.endswith("/VALIDATION_REPORT.md") for path in paths))
        self.assertNotIn("ergoskills.build.json", paths)

    def test_existing_destination_is_preserved(self):
        self.output.mkdir()
        original = self.output / "existing.txt"
        original.write_text("keep this\n", encoding="utf-8")
        result = self.run_builder()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual([path.name for path in self.output.iterdir()], ["existing.txt"])
        self.assertEqual(original.read_text(encoding="utf-8"), "keep this\n")

    def test_transient_windows_rename_error_is_retried(self):
        from adapters.codex.build import build_bundle

        rename = Path.rename
        attempts = 0

        def rename_with_transient_error(source, target):
            nonlocal attempts
            attempts += 1
            if attempts == 1:
                error = PermissionError("Temporary Windows rename failure")
                error.winerror = 5
                raise error
            return rename(source, target)

        with patch.object(Path, "rename", rename_with_transient_error):
            build_bundle(REPO_ROOT, self.output, manifest_kind="portable")
        self.assertGreaterEqual(attempts, 2)
        self.assertTrue((self.output / "plugin.json").is_file())

    def test_revision_change_makes_bundle_ineligible(self):
        from adapters.codex.build import build_bundle

        states = [("a" * 40, False), ("b" * 40, False)]
        with patch("adapters.codex.build._git_state", side_effect=states):
            with self.assertRaisesRegex(ValueError, "Source revision changed"):
                build_bundle(REPO_ROOT, self.output, manifest_kind="portable")
        self.assertFalse(self.output.exists())

    def test_dirty_source_is_recorded(self):
        root = self.source_fixture()
        (root / "modules" / "orchestrator.md").write_text("development input\n", encoding="utf-8")
        receipt = self.build(source=root)
        self.assertTrue(receipt["source_dirty"])
        self.assertEqual(receipt["source_revision"], self.git(root, "rev-parse", "HEAD"))
        self.assertEqual(
            (self.output / SKILL_DIRECTORY / "modules" / "orchestrator.md").read_text(encoding="utf-8"),
            "development input\n",
        )


if __name__ == "__main__":
    unittest.main()
