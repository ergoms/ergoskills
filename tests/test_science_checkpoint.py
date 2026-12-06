"""Exercise the Science checkpoint commands from disposable task directories."""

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


class ScienceCheckpointWriterTests(unittest.TestCase):
    marker = "<!-- ergoskills:updated-map -->"
    appendix = "## Appendix A\r\n\r\nТаблица А.\r\n\r\n## Appendix B\r\n10 → 30 ms.\r\n".encode()
    body = "# Shorter manuscript\n\nRevised finding.\n"

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.task = Path(temp.name) / "task"
        (self.task / "raw").mkdir(parents=True)
        (self.task / "raw/a.md").write_text("Original evidence", encoding="utf-8")
        self.old = self.task / "N1-v3.md"
        self.old.write_bytes(b"# Old text\n\nSuperseded prose.\n\n" + self.appendix)
        self.state = self.task / "research-state.md"
        self.state.write_text(self.map_text("N1-v3.md"), encoding="utf-8")

    def map_text(self, draft):
        declaration = json.dumps({"draft": draft, "sources": ["raw/a.md"]})
        return f"# Continuation notes\n<!-- ergoskills:checkpoint {declaration} -->\n"

    def run_writer(self, payload, target="N1-v4.md", tail="## Appendix A"):
        return subprocess.run(
            [sys.executable, "-X", "utf8", "-B", str(SCRIPT.with_name("write_checkpoint.py")),
             self.state.name, target, "--preserve-tail", tail],
            cwd=self.task, input=payload, capture_output=True, encoding="utf-8", timeout=10,
        )

    def snapshot(self):
        return {p: p.read_bytes() for p in self.task.parent.rglob("*") if p.is_file()}

    def test_saves_draft_with_exact_appendices_and_replaces_map(self):
        originals = self.snapshot()
        new_map = self.map_text("N1-v4.md")
        result = self.run_writer(f"{self.body}\n{self.marker}\n{new_map}")
        self.assertEqual(result.returncode, 0, result.stderr)
        target = self.task / "N1-v4.md"
        draft = target.read_bytes()
        self.assertTrue(draft.endswith(self.appendix))
        self.assertEqual(draft.count(self.appendix), 1)
        self.assertEqual(draft[:-len(self.appendix)].decode().strip(), self.body.strip())
        self.assertEqual(self.state.read_text(encoding="utf-8").strip(), new_map.strip())
        after = self.snapshot()
        self.assertEqual(after.keys(), originals.keys() | {target})
        for path in originals.keys() - {self.state}:
            self.assertEqual(after[path], originals[path])
        self.assertRegex(result.stdout, r"Words:[^\n]*\d")
        self.assertIn(target.name, result.stdout)
        for content in ["Revised finding.", "Таблица А.", "Continuation notes", "Original evidence"]:
            self.assertNotIn(content, result.stdout)

    def test_rejects_invalid_input_without_writing_either_output(self):
        new_map = self.map_text("N1-v4.md")
        valid = f"{self.body}\n{self.marker}\n{new_map}"
        (self.task / "existing.md").write_text("Keep this file", encoding="utf-8")
        for label, payload, target, tail in [
            ("missing separator", self.body + new_map, "N1-v4.md", "## Appendix A"),
            ("inline separator", self.body + "see " + self.marker + "\n" + new_map, "N1-v4.md", "## Appendix A"),
            ("two separators", valid + self.marker + "\n", "N1-v4.md", "## Appendix A"),
            ("missing heading", valid, "N1-v4.md", "## Appendix Z"),
            ("map names another draft", valid, "other.md", "## Appendix A"),
            ("existing target", valid.replace("N1-v4.md", "existing.md"), "existing.md", "## Appendix A"),
            ("escaping target", valid.replace("N1-v4.md", "../escape.md"), "../escape.md", "## Appendix A"),
        ]:
            with self.subTest(label=label):
                before = self.snapshot()
                self.assertNotEqual(self.run_writer(payload, target, tail).returncode, 0)
                self.assertEqual(self.snapshot(), before)

    def test_rejects_ambiguous_heading_without_writing_either_output(self):
        self.old.write_bytes(self.old.read_bytes() + self.appendix)
        before = self.snapshot()
        payload = f"{self.body}\n{self.marker}\n{self.map_text('N1-v4.md')}"
        self.assertNotEqual(self.run_writer(payload).returncode, 0)
        self.assertEqual(self.snapshot(), before)
