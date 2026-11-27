"""Tests for the educational configuration language parser."""

import unittest

from parser import parse_text


class ParserStageOneTests(unittest.TestCase):
    """Test decimal values and nested dictionaries."""

    def test_parses_positive_and_negative_decimals(self) -> None:
        self.assertEqual(parse_text("1.5 -2.25"), [1.5, -2.25])

    def test_parses_dictionary(self) -> None:
        source = "dict(port=8080.0, child=dict(rate=1.5))"
        self.assertEqual(
            parse_text(source), [{"port": 8080.0, "child": {"rate": 1.5}}]
        )

    def test_rejects_duplicate_dictionary_keys(self) -> None:
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            parse_text("dict(port=1.0, port=2.0)")

    def test_ignores_single_line_comment(self) -> None:
        self.assertEqual(parse_text("-- note\n1.5"), [1.5])

    def test_ignores_multiline_comment(self) -> None:
        source = "#[ first\nsecond ]# 2.5"
        self.assertEqual(parse_text(source), [2.5])

    def test_reports_line_for_syntax_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "строке 2"):
            parse_text("1.0\ndict(value=)")


if __name__ == "__main__":
    unittest.main()
