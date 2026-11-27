"""Parse and evaluate the educational configuration language with Lark."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from lark import Lark, Transformer
from lark.exceptions import UnexpectedInput, VisitError


GRAMMAR_PATH = Path(__file__).with_name("config_language.lark")


@dataclass(frozen=True)
class VariableDeclaration:
    """Mark a compile-time declaration that is not emitted as output."""

    name: str


class ValueTransformer(Transformer):
    """Evaluate parsed syntax while maintaining compile-time variables."""

    def __init__(self) -> None:
        super().__init__()
        self.variables: dict[str, float | dict[str, object]] = {}

    def start(self, statements: list[object]) -> list[object]:
        """Return evaluated output values, excluding variable declarations."""
        return [
            item for item in statements
            if not isinstance(item, VariableDeclaration)
        ]

    def number(self, values: list[object]) -> float:
        """Convert a numeric token to a floating point value."""
        return float(str(values[0]))

    def variable(self, values: list[object]) -> float:
        """Resolve a variable reference or report an undefined name."""
        name = str(values[0])
        if name not in self.variables:
            raise ValueError(f"Undefined constant: {name}")
        value = self.variables[name]
        if not isinstance(value, (int, float)):
            raise ValueError(f"Constant {name} is not numeric")
        return float(value)

    def pair(self, values: list[object]) -> tuple[str, object]:
        """Return one dictionary key and its evaluated value."""
        return str(values[0]), values[1]

    def dictionary(self, values: list[object]) -> dict[str, object]:
        """Build a dictionary and reject duplicate keys."""
        result: dict[str, object] = {}
        for key, value in values:
            if key in result:
                raise ValueError(f"Duplicate dictionary key: {key}")
            result[key] = value
        return result

    def var_decl(self, values: list[object]) -> VariableDeclaration:
        """Save one compile-time variable for following expressions."""
        name = str(values[0])
        if name in self.variables:
            raise ValueError(f"Constant already declared: {name}")
        self.variables[name] = values[1]
        return VariableDeclaration(name)

    def const_expr(self, values: list[object]) -> object:
        """Return the computed value inside dollar delimiters."""
        return values[0]

    def sum_expr(self, values: list[object]) -> float:
        """Evaluate addition and subtraction from left to right."""
        result = float(values[0])
        for index in range(1, len(values), 2):
            operator = str(values[index])
            operand = float(values[index + 1])
            result = result + operand if operator == "+" else result - operand
        return result

    def product_expr(self, values: list[object]) -> float:
        """Evaluate multiplication and division from left to right."""
        result = float(values[0])
        for index in range(1, len(values), 2):
            operator = str(values[index])
            operand = float(values[index + 1])
            if operator == "/" and operand == 0:
                raise ValueError("Division by zero in constant expression")
            result = result * operand if operator == "*" else result / operand
        return result

    def abs_func(self, values: list[object]) -> float:
        """Evaluate the supported absolute-value function."""
        return abs(float(values[0]))

    def pow_func(self, values: list[object]) -> float:
        """Evaluate the supported two-argument power function."""
        try:
            return float(pow(float(values[0]), float(values[1])))
        except (OverflowError, ValueError) as error:
            raise ValueError(f"Invalid pow() arguments: {error}") from error


def parse_text(text: str) -> list[object]:
    """Parse and evaluate source, reporting user-friendly DSL errors."""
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
