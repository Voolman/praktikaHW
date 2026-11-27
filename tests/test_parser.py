"""Tests for the educational configuration language parser."""

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from parser import parse_text


class ParserStageThreeTests(unittest.TestCase):
    """Test nested values, comments, variables, and arithmetic expressions."""

    def test_parses_decimal_and_nested_dictionary(self) -> None:
        source = "dict(port=8080.0, child=dict(rate=1.5))"
        self.assertEqual(
            parse_text(source), [{"port": 8080.0, "child": {"rate": 1.5}}]
        )

    def test_parses_signed_decimal_values(self) -> None:
        self.assertEqual(parse_text("1.5 -2.25"), [1.5, -2.25])

    def test_comments_are_ignored(self) -> None:
        source = "-- line\n#[ block\ncomment ]# 2.5"
        self.assertEqual(parse_text(source), [2.5])

    def test_declared_values_compute_arithmetic(self) -> None:
        source = "var base 2.0; dict(value=$base + 3.0 * 4.0$)"
        self.assertEqual(parse_text(source), [{"value": 14.0}])

    def test_abs_and_pow_functions(self) -> None:
        source = "dict(a=$abs(-3.5)$, b=$pow(2.0, 3.0)$)"
        self.assertEqual(parse_text(source), [{"a": 3.5, "b": 8.0}])

    def test_subtraction_and_division(self) -> None:
        self.assertEqual(parse_text("$8.0 - 2.0 / 2.0$"), [7.0])

    def test_undefined_constant_is_reported(self) -> None:
        with self.assertRaisesRegex(ValueError, "Undefined constant"):
            parse_text("$missing + 1.0$")

    def test_division_by_zero_is_reported(self) -> None:
        with self.assertRaisesRegex(ValueError, "Division by zero"):
            parse_text("$1.0 / 0.0$")

    def test_duplicate_keys_and_constants_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            parse_text("dict(x=1.0, x=2.0)")
        with self.assertRaisesRegex(ValueError, "already declared"):
            parse_text("var x 1.0; var x 2.0;")

    def test_syntax_error_includes_line(self) -> None:
        with self.assertRaisesRegex(ValueError, "строке 2"):
            parse_text("1.0\ndict(value=)")


if __name__ == "__main__":
    unittest.main()
