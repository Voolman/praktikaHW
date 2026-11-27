"""Parse the educational configuration language with Lark."""

from __future__ import annotations

from pathlib import Path

from lark import Lark, Transformer
from lark.exceptions import UnexpectedInput, VisitError


GRAMMAR_PATH = Path(__file__).with_name("config_language.lark")


class ValueTransformer(Transformer):
    """Convert parsed numeric and dictionary syntax into Python values."""

    def start(self, values: list[object]) -> list[object]:
        """Return all parsed top-level values."""
        return values

    def number(self, values: list[object]) -> float:
        """Convert a decimal token to a floating point value."""
        return float(str(values[0]))

    def pair(self, values: list[object]) -> tuple[str, object]:
        """Return one dictionary field name and its parsed value."""
        return str(values[0]), values[1]

    def dictionary(self, values: list[object]) -> dict[str, object]:
        """Build a dictionary from its field tuples."""
        result: dict[str, object] = {}
        for key, value in values:
            if key in result:
                raise ValueError(f"Duplicate dictionary key: {key}")
            result[key] = value
        return result


def parse_text(text: str) -> list[object]:
    """Parse DSL source and return the resulting top-level values."""
    grammar = GRAMMAR_PATH.read_text(encoding="utf-8")
    parser = Lark(grammar, parser="lalr", start="start")
    try:
        tree = parser.parse(text)
    except UnexpectedInput as error:
        context = error.get_context(text, span=30).strip()
        message = f"Синтаксическая ошибка в строке {error.line}"
        if context:
            message = f"{message}: {context}"
        raise ValueError(message) from error
    try:
        return ValueTransformer().transform(tree)
    except VisitError as error:
        if isinstance(error.orig_exc, ValueError):
            raise error.orig_exc from error
        raise
