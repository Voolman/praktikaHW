"""Serialize evaluated configuration values into XML."""

from __future__ import annotations

import xml.etree.ElementTree as element_tree


def values_to_xml(values: list[object]) -> str:
    """Convert top-level DSL values into a stable XML document."""
    root = element_tree.Element("configuration")
    for value in values:
        append_value(root, "value", value)
    element_tree.indent(root, space="  ")
    return element_tree.tostring(
        root, encoding="unicode", xml_declaration=True
    )


def append_value(
    parent: element_tree.Element, tag: str, value: object
) -> None:
    """Append one scalar or nested dictionary value to an XML parent."""
    if isinstance(value, dict):
        element = element_tree.SubElement(parent, "dict")
        for key, nested in value.items():
            entry = element_tree.SubElement(element, "entry", name=key)
            append_value(entry, "value", nested)
        return
    if isinstance(value, (int, float)):
        element = element_tree.SubElement(parent, "number")
        element.text = format(value, ".15g")
        return
    name = type(value).__name__
    raise ValueError(f"Cannot serialize unsupported value: {name}")
