"""Tests for XML serialization and the translator CLI."""

import contextlib
import io
import tempfile
import unittest
import xml.etree.ElementTree as element_tree
from pathlib import Path
from unittest.mock import patch
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from main import main
from parser import parse_text
from xml_writer import values_to_xml


class TranslationTests(unittest.TestCase):
    """Verify XML output and end-to-end command-line translation."""

    def test_nested_dictionary_is_serialized(self) -> None:
        values = parse_text("dict(server=dict(port=8080.0), rate=1.5)")
        document = element_tree.fromstring(values_to_xml(values))
        self.assertEqual(document.tag, "configuration")
        self.assertEqual(
            document.findtext(".//entry[@name='port']/number"), "8080"
        )

    def test_cli_reads_stdin_and_writes_xml_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "output.xml"
            output = io.StringIO()
            with patch("sys.stdin", io.StringIO("dict(port=80.0)")):
                with contextlib.redirect_stdout(output):
                    result = main(["--output", str(target)])
            self.assertEqual(result, 0)
            self.assertEqual(
                element_tree.parse(target).getroot().tag, "configuration"
            )
            self.assertIn("XML written", output.getvalue())

    def test_cli_reports_syntax_errors_and_does_not_write_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "bad.xml"
            errors = io.StringIO()
            with patch("sys.stdin", io.StringIO("dict(x=)")):
                with contextlib.redirect_stderr(errors):
                    result = main(["--output", str(target)])
            self.assertEqual(result, 1)
            self.assertFalse(target.exists())
            self.assertIn(
                "Синтаксическая ошибка", errors.getvalue()
            )


if __name__ == "__main__":
    unittest.main()
