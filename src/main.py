"""Command-line interface for translating DSL input to XML."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from parser import parse_text
from xml_writer import values_to_xml


def build_parser() -> argparse.ArgumentParser:
    """Create the translator's command-line parser."""
    parser = argparse.ArgumentParser(
        description="Translate the educational configuration language to XML"
    )
    parser.add_argument(
        "-o", "--output", required=True, type=Path,
        help="Destination XML file path",
    )
    return parser


def main(arguments: list[str] | None = None) -> int:
    """Read source from stdin, translate it, and write the XML output file."""
    options = build_parser().parse_args(arguments)
    source = sys.stdin.read()
    try:
        values = parse_text(source)
        xml_text = values_to_xml(values)
        options.output.write_text(xml_text + "\n", encoding="utf-8")
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"XML written to {options.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
