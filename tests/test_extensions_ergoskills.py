"""Verify caller-approved private extension admission and public isolation."""

from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from adapters.codex.build import build_bundle
from adapters.codex.profile import inspect_extension
from ergoskills.extensions import admit_extension


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "evaluation" / "cases" / "extensions" / "fixtures" / "synthetic-notes"
SOURCE = "https://example.test/ergoskills/synthetic-notes"
REVISION = "a" * 40
CORE_API = "0.1.0"
CORE_RANGE = {"min_inclusive": "0.1.0", "max_exclusive": "0.2.0"}
SKILL_ID = "example.synthetic-notes.reminder"


def profile_for(extension, **pins):
    return {"schema_version": 1, "extensions": [{
        "id": extension["id"],
        "source": extension["source"],
        "package_name": extension["package_name"],
        "skill_ids": [SKILL_ID],
        "core_api": CORE_RANGE,
        **pins,
    }]}


class ExtensionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.scratch = Path(directory.name)
        self.package = self.scratch / "extension"
        shutil.copytree(FIXTURE, self.package)
        self.extension = inspect_extension(self.package)
        self.profile = profile_for(self.extension, sha256=self.extension["sha256"])
        self.installed = [{"id": "ergoskills.core", "name": "ergoskills-router", "version": CORE_API}]

    def admit(self, extension=None, profile=None, installed=None, api=CORE_API):
        return admit_extension(
            self.profile if profile is None else profile,
            self.extension if extension is None else extension,
            self.installed if installed is None else installed,
            api,
        )

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.package), *args], encoding="utf-8", timeout=15,
        ).strip()

    def initialize_git(self):
        self.git("init", "--quiet", "--template=")
        self.git("config", "core.autocrlf", "false")
        self.git("config", "user.name", "ErgoSkills Test")
        self.git("config", "user.email", "ergoskills@example.test")
        self.git("remote", "add", "origin", SOURCE)
        self.git("add", ".")
        self.git("commit", "--quiet", "--no-gpg-sign", "-m", "Create synthetic extension")

    def test_pinned_synthetic_extension_allowed(self):
        self.assertEqual(self.admit(), [])
        both = {**self.extension, "revision": REVISION}
        self.assertEqual(self.admit(both, profile_for(both, sha256=both["sha256"], revision=REVISION)), [])

    def test_changed_revision_or_digest_rejected(self):
        observed = {**self.extension, "revision": REVISION, "tag": "v1"}
        profile = profile_for(observed, revision=REVISION, sha256=observed["sha256"])
        for changed in [{**observed, "revision": "b" * 40}, {**observed, "sha256": "b" * 64}]:
            with self.subTest(changed=changed):
                self.assertIn("PIN_MISMATCH", {issue["code"] for issue in self.admit(changed, profile)})

    def test_core_api_mismatch_rejected(self):
        self.assertIn("CORE_API_MISMATCH", {issue["code"] for issue in self.admit(api="0.2.0")})
        changed = {**self.extension, "core_api": {"min_inclusive": "0.0.1", "max_exclusive": "0.1.0"}}
        self.assertIn("CORE_API_MISMATCH", {issue["code"] for issue in self.admit(changed)})

    def test_name_collision_rejected_before_use(self):
        installed = [*self.installed, {"id": "example.other", "name": "SYNTHETIC-NOTE", "version": "1.0.0"}]
        self.assertIn("DUPLICATE_NAME", {issue["code"] for issue in self.admit(installed=installed)})

    def test_duplicate_active_installation_rejected(self):
        installed = [*self.installed, *self.installed]
        self.assertIn("DUPLICATE_ID", {issue["code"] for issue in self.admit(installed=installed)})

    def test_source_and_exact_skill_selection_are_required(self):
        wrong_source = {**self.extension, "source": "https://other.example.test/notes"}
        self.assertIn("SOURCE_MISMATCH", {issue["code"] for issue in self.admit(wrong_source)})
        changed = deepcopy(self.extension)
        changed["skills"][0]["contract"]["id"] = "example.unapproved"
        self.assertIn("SKILL_SET_MISMATCH", {issue["code"] for issue in self.admit(changed)})
        tag_only = profile_for(self.extension, tag="v1")
        self.assertIn("PROFILE_INVALID", {issue["code"] for issue in self.admit(profile=tag_only)})

    def test_required_dependency_must_be_available(self):
        self.assertIn("DEPENDENCY_MISSING", {issue["code"] for issue in self.admit(installed=[])})

    def test_edited_snapshot_has_different_digest(self):
        skill = self.package / "skills" / "synthetic-note" / "SKILL.md"
        skill.write_bytes(skill.read_bytes() + b"\nA new line in the package.\n")
        changed = inspect_extension(self.package)
        self.assertIn("PIN_MISMATCH", {issue["code"] for issue in self.admit(changed)})

    def test_extra_entrypoint_in_the_package_is_rejected(self):
        extra = self.package / "skills" / "extra"
        extra.mkdir()
        (extra / "SKILL.md").write_text("---\nname: extra\ndescription: Extra\n---\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "entrypoints"):
            inspect_extension(self.package)

    def test_git_pin_is_bound_to_commit_and_working_bytes(self):
        self.initialize_git()
        observed = inspect_extension(self.package, verify_revision=True)
        self.assertEqual(observed["revision"], self.git("rev-parse", "HEAD"))
        self.assertEqual(self.admit(observed, profile_for(observed, revision=observed["revision"])), [])
        skill = self.package / "skills" / "synthetic-note" / "SKILL.md"
        skill.write_bytes(skill.read_bytes() + b"\nA local change.\n")
        with self.assertRaisesRegex(ValueError, "Git revision bytes"):
            inspect_extension(self.package, verify_revision=True)

    def test_moved_git_tag_is_not_approval_for_new_commit(self):
        self.initialize_git()
        self.git("tag", "v1")
        old = inspect_extension(self.package, verify_revision=True)
        profile = profile_for(old, revision=old["revision"])
        skill = self.package / "skills" / "synthetic-note" / "SKILL.md"
        skill.write_bytes(skill.read_bytes() + b"\nVersion two.\n")
        self.git("add", ".")
        self.git("commit", "--quiet", "--no-gpg-sign", "-m", "Update the synthetic extension")
        self.git("tag", "--force", "v1")
        new = inspect_extension(self.package, verify_revision=True)
        self.assertEqual(self.git("rev-parse", "v1"), new["revision"])
        self.assertEqual(new["tag"], old["tag"])
        self.assertIn("PIN_MISMATCH", {item["code"] for item in self.admit(new, profile)})

    def test_removed_grant_blocks_admission_and_leaves_existing_catalog(self):
        self.assertEqual(self.admit(), [])
        restored = {"schema_version": 1, "extensions": []}
        self.assertEqual(
            [issue["code"] for issue in self.admit(profile=restored)],
            ["EXTENSION_NOT_APPROVED"],
        )
        self.assertEqual(self.installed, [{"id": "ergoskills.core", "name": "ergoskills-router", "version": CORE_API}])

    def test_invalid_frontmatter_is_an_input_error(self):
        skill = self.package / "skills" / "synthetic-note" / "SKILL.md"
        skill.write_text(
            "---\nname: synthetic-note\ndescription: [invalid\n---\n", encoding="utf-8",
        )
        result = subprocess.run(
            [sys.executable, "-B", "-m", "adapters.codex.profile", "inspect", "--extension", str(self.package)],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout)["issues"][0]["code"], "INPUT_INVALID")

    def test_codenamed_package_must_match_approved_manifest_identity(self):
        changed = {**self.extension, "package_name": "other-package"}
        self.assertIn("PACKAGE_NAME_MISMATCH", {item["code"] for item in self.admit(changed)})

    def test_managed_inventory_can_reject_an_unexpected_active_skill(self):
        profile = {**self.profile, "active_skill_ids": ["ergoskills.core"]}
        self.assertEqual(self.admit(profile=profile), [])
        extra = {"id": "example.extra", "name": "unrelated-extra", "version": "0.1.0"}
        issues = self.admit(profile=profile, installed=[*self.installed, extra])
        self.assertEqual([item["code"] for item in issues], ["ACTIVE_SET_MISMATCH"])

    def test_revision_requires_consistent_commit_and_tree_objects(self):
        from adapters.codex.profile import _git

        self.initialize_git()
        for kind in ("commit", "tree"):
            with self.subTest(kind=kind):
                def inconsistent_object(root, *arguments):
                    data = _git(root, *arguments)
                    if arguments[:2] == ("cat-file", kind):
                        return data + b"\nUnexpected object bytes"
                    return data

                with patch("adapters.codex.profile._git", side_effect=inconsistent_object):
                    with self.assertRaisesRegex(ValueError, "Git object integrity"):
                        inspect_extension(self.package, verify_revision=True)

    def test_public_bundle_has_no_private_payload_or_reference(self):
        public = self.scratch / "public"
        receipt = build_bundle(ROOT, public, manifest_kind="portable")
        self.assertEqual({skill["name"] for skill in receipt["skills"]}, {
            "ergoskills-router", "ergoskills-engineering", "soviet-scientific-writing",
        })
        markers = (SOURCE.encode(), SKILL_ID.encode(), b"SYNTHETIC-NOTE-73")
        for item in receipt["files"]:
            path = item["path"]
            data = (public / path).read_bytes()
            self.assertFalse(any(marker in data or marker in path.encode() for marker in markers), path)

    def test_profile_preflight_cli_does_not_modify_the_package(self):
        profile_path = self.scratch / "profile.json"
        catalog_path = self.scratch / "catalog.json"
        profile_path.write_text(json.dumps(self.profile), encoding="utf-8")
        catalog_path.write_text(json.dumps(self.installed), encoding="utf-8")
        command = [
            sys.executable, "-B", "-m", "adapters.codex.profile", "check",
            "--extension", str(self.package), "--profile", str(profile_path),
            "--installed-catalog", str(catalog_path), "--core-api-version", CORE_API,
        ]
        for installed, expected in [(self.installed, 0), ([], 1)]:
            with self.subTest(expected=expected):
                catalog_path.write_text(json.dumps(installed), encoding="utf-8")
                result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=30)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                self.assertEqual(json.loads(result.stdout)["valid"], expected == 0)
        self.assertEqual(inspect_extension(self.package), self.extension)
