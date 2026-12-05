"""Verify workspace-local task state and the revision boundary."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from ergoskills.state import StateConflict, read_task, write_task


class TaskStateTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.path = self.root / ".ergoskills" / "state" / "demo-1.json"
        self.state = {
            "schema_version": 1,
            "task_id": "demo-1",
            "goal": "Review the example document",
            "stage": "Discovery",
            "depth": "STANDARD",
            "source_revisions": {"draft.md": "sha256:draft-v1"},
            "artifact_revisions": {},
            "open_items": ["Check the references"],
            "authorization_refs": ["decision:review-draft"],
            "next_step": "Read referenced sources",
        }

    def test_create_and_resume_task(self):
        self.assertIsNone(read_task(self.root, "demo-1"))
        first = write_task(self.root, self.state, expected_revision=None)
        self.assertEqual(first["revision"], 1)
        self.assertNotIn("revision", self.state)
        self.assertEqual(read_task(self.root, "demo-1"), first)
        second = write_task(self.root, {**first, "stage": "Design"}, expected_revision=1)
        self.assertEqual(second["revision"], 2)
        self.assertEqual(read_task(self.root, "demo-1"), second)

    def test_stale_revision_preserves_last_good_record(self):
        first = write_task(self.root, self.state, expected_revision=None)
        last = write_task(self.root, first, expected_revision=1)
        for expected in [None, 1]:
            with self.subTest(expected=expected), self.assertRaises(StateConflict):
                write_task(self.root, self.state, expected_revision=expected)
        self.assertEqual(read_task(self.root, "demo-1"), last)

    def test_locked_record_preserves_last_good_record(self):
        first = write_task(self.root, self.state, expected_revision=None)
        ready = self.root / "writer-ready"
        child = """
import sys
import time
from pathlib import Path
from unittest.mock import patch
from ergoskills.state import read_task, write_task

root, ready = map(Path, sys.argv[1:])

def hold_before_replace(path, state):
    ready.touch()
    time.sleep(60)

with patch("ergoskills.state._replace_record", side_effect=hold_before_replace):
    write_task(root, read_task(root, "demo-1"), expected_revision=1)
"""
        process = subprocess.Popen(
            [sys.executable, "-B", "-c", child, str(self.root), str(ready)],
            cwd=Path(__file__).resolve().parents[1], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        try:
            deadline = time.monotonic() + 15
            while not ready.exists() and process.poll() is None and time.monotonic() < deadline:
                time.sleep(0.02)
            self.assertTrue(ready.exists(), "Writer stopped before it reached the replace boundary")
            with self.assertRaises(StateConflict):
                write_task(self.root, self.state, expected_revision=1)
            self.assertEqual(read_task(self.root, "demo-1"), first)
        finally:
            process.kill()
            process.communicate(timeout=10)
        self.assertEqual(read_task(self.root, "demo-1"), first)
        updated = write_task(self.root, first, expected_revision=1)
        self.assertEqual(updated["revision"], 2)

    def test_invalid_identifier_cannot_escape_state_directory(self):
        for task_id in ["../outside", r"..\outside", "C:outside", "con", "com1", "demo.", "a" * 65]:
            with self.subTest(task_id=task_id):
                with self.assertRaises(ValueError):
                    write_task(self.root, {**self.state, "task_id": task_id}, expected_revision=None)
                with self.assertRaises(ValueError):
                    read_task(self.root, task_id)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_interrupted_write_preserves_previous_record(self):
        first = write_task(self.root, self.state, expected_revision=None)
        original = self.path.read_bytes()
        with patch("ergoskills.state.os.replace", side_effect=OSError("interrupted")), self.assertRaises(OSError):
            write_task(self.root, {**first, "stage": "Design"}, expected_revision=1)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.path.parent.glob("*.tmp")), [])
        updated = write_task(self.root, first, expected_revision=1)
        self.assertEqual(updated["revision"], 2)

    def test_schema_version_must_be_supported(self):
        first = write_task(self.root, self.state, expected_revision=None)
        unsupported = {**first, "schema_version": 2}
        with self.assertRaisesRegex(ValueError, "schema_version"):
            write_task(self.root, unsupported, expected_revision=1)
        self.assertEqual(read_task(self.root, "demo-1"), first)
        self.path.write_text(json.dumps(unsupported), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "schema_version"):
            read_task(self.root, "demo-1")

    def test_revision_requires_json_integer_syntax(self):
        first = write_task(self.root, self.state, expected_revision=None)
        self.path.write_text(json.dumps({**first, "revision": 1e30}), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "revision"):
            write_task(self.root, self.state, expected_revision=int(1e30))

    def test_corrupt_state_is_not_treated_as_missing(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("{", encoding="utf-8")
        with self.assertRaises(ValueError):
            write_task(self.root, self.state, expected_revision=None)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{")
