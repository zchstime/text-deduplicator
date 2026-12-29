import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from text_deduplicator.__main__ import find, main


class MarkdownTests(unittest.TestCase):
    def test_sections_include_heading_and_span_paragraphs(self):
        text = "\nIntro\n## Note\nFirst.\n\nLast.\n## Note\nFirst.\n\nLast."
        self.assertEqual(find(text, markdown=True), [{
            "a": 2, "b": 3, "a_line": 3, "b_line": 7,
            "similarity": 1.0, "exact": True, "preview": "## Note First. Last.",
        }])

    def test_ignore_hashes_inside_fences_and_non_headings(self):
        for fence in ("```", "~~~~"):
            with self.subTest(fence=fence):
                section = f"   ### Title\n{fence}text\n# example\n{fence}\n#tag\n    # indented\n"
                rows = find(section * 2, markdown=True)
                self.assertEqual(len(rows), 1)
                self.assertEqual((rows[0]["a_line"], rows[0]["b_line"]), (1, 7))

    def test_inline_backticks_do_not_start_a_fence(self):
        row, = find("```inline```\n# Note\n# Note", markdown=True)
        self.assertEqual((row["a_line"], row["b_line"]), (2, 3))

    def test_default_json_keeps_paragraph_shape(self):
        self.assertEqual(find("Hi\n\nHi"), [{
            "a": 1, "b": 2, "similarity": 1.0, "exact": True, "preview": "Hi",
        }])

    def test_cli_reports_source_lines(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.md"
            path.write_text("\n# Note\nOne\n# Note\nOne\n", encoding="utf-8")
            output = io.StringIO()
            with redirect_stdout(output):
                main([str(path), "--markdown"])
            self.assertIn("lines 2 and 4", output.getvalue())
            output = io.StringIO()
            with redirect_stdout(output):
                main([str(path), "--markdown", "--json"])
            row, = json.loads(output.getvalue())
            self.assertEqual((row["a_line"], row["b_line"]), (2, 4))
