"""Serialize evaluated configuration values into XML."""

from __future__ import annotations

import xml.etree.ElementTree as ET


def values_to_xml(values: list[object]) -> str:
    """Convert top-level DSL values into a stable XML document."""
    root = ET.Element("configuration")
    for value in values:
        append_value(root, "value", value)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="unicode", xml_declaration=True)


def append_value(parent: ET.Element, tag: str, value: object) -> None:
    """Append one scalar or nested dictionary value to an XML parent."""
    if isinstance(value, dict):
        element = ET.SubElement(parent, "dict")
        for key, nested in value.items():
            entry = ET.SubElement(element, "entry", name=key)
            append_value(entry, "value", nested)
        return
    if isinstance(value, (int, float)):
        element = ET.SubElement(parent, "number")
        element.text = format(value, ".15g")
        return
    name = type(value).__name__
    raise ValueError(f"Cannot serialize unsupported value: {name}")
