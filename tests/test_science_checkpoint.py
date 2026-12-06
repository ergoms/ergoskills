"""Exercise the Science checkpoint reader from a disposable task directory."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "packages/science/scripts/read_checkpoint.py"


class ScienceCheckpointTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.task = Path(temp.name) / "task"
        (self.task / "raw").mkdir(parents=True)
        self.state = self.task / "research-state.md"
        (self.task / "article.md").write_text("Текущая рукопись", encoding="utf-8")
        (self.task / "raw/a.md").write_text("First original", encoding="utf-8")
        (self.task / "raw/b.md").write_text("Second original", encoding="utf-8")
        (self.task / "prior.md").write_text("Superseded result", encoding="utf-8")

    def run_reader(self):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), self.state.name], cwd=self.task,
            capture_output=True, encoding="utf-8", timeout=10,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )

    def write_declaration(self, draft, sources):
        declaration = json.dumps({"draft": draft, "sources": sources})
        self.state.write_text(
            f"# Working map\n<!-- ergoskills:checkpoint {declaration} -->\n",
            encoding="utf-8",
        )

    def assert_rejected(self):
        result = self.run_reader()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout, "")

    def test_streams_current_draft_and_declared_originals_once_in_order(self):
        self.write_declaration("article.md", ["raw/b.md", "./article.md", "raw/a.md", "./raw/b.md"])
        originals = {p: p.read_bytes() for p in self.task.rglob("*") if p.is_file()}
        result = self.run_reader()
        self.assertEqual(result.returncode, 0, result.stderr)
        headings = [line for line in result.stdout.splitlines() if line.startswith("=== ")]
        self.assertEqual(headings, [
            "=== research-state.md ===", "=== article.md ===", "=== raw/b.md ===",
            "=== raw/a.md ===", "=== End checkpoint ===",
        ])
        for heading, following, content in zip(headings, headings[1:], [
            "# Working map", "Текущая рукопись", "Second original", "First original",
        ]):
            section = result.stdout.split(heading, 1)[1].split(following, 1)[0]
            self.assertIn(content, section)
            self.assertEqual(result.stdout.count(content), 1)
        self.assertNotIn("Superseded result", result.stdout)
        self.assertEqual({p: p.read_bytes() for p in self.task.rglob("*") if p.is_file()}, originals)

    def test_rejects_missing_or_invalid_declaration(self):
        for declaration in ["", "<!-- ergoskills:checkpoint {bad json} -->",
                            '<!-- ergoskills:checkpoint {"draft":"article.md","sources":"raw/a.md"} -->']:
            with self.subTest(declaration=declaration):
                self.state.write_text(f"# Working map\n{declaration}\n", encoding="utf-8")
                self.assert_rejected()

    def test_rejects_escape_missing_file_and_directory_without_partial_output(self):
        (self.task.parent / "outside.md").write_text("External material", encoding="utf-8")
        for draft, sources in [
            ("../outside.md", ["raw/a.md"]), ("article.md", ["raw/a.md", "../outside.md"]),
            ("missing.md", ["raw/a.md"]), ("article.md", ["raw/a.md", "missing.md"]),
            ("article.md", ["raw"]),
        ]:
            with self.subTest(draft=draft, sources=sources):
                self.write_declaration(draft, sources)
                self.assert_rejected()
