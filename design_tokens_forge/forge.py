"""Core conversion logic: brand definition -> design token artifacts.

A brand definition is a nested mapping of token groups, e.g.::

    {"color": {"primary": "#2D6CDF"}, "spacing": {"md": "16px"}}

The top-level ``name`` key (if present) is treated as metadata, not a token.
"""

from __future__ import annotations

import json
from typing import Any, Dict

# Keys that describe the brand rather than emit a token.
_META_KEYS = {"name", "version", "description"}


def flatten(brand: Dict[str, Any]) -> Dict[str, str]:
    """Flatten a nested brand definition into ``group-key -> value`` pairs.

    Nesting of any depth is supported; segments are joined with ``-``.
    """
    tokens: Dict[str, str] = {}

    def walk(prefix: str, node: Any) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                segment = f"{prefix}-{key}" if prefix else str(key)
                walk(segment, value)
        else:
            tokens[prefix] = str(node)

    for group, value in brand.items():
        if group in _META_KEYS:
            continue
        walk(str(group), value)

    return tokens


def to_css(tokens: Dict[str, str]) -> str:
    """Render flat tokens as CSS custom properties under ``:root``."""
    lines = ["  --{}: {};".format(name, value) for name, value in tokens.items()]
    return ":root {\n" + "\n".join(lines) + "\n}\n"


def to_style_dictionary(brand: Dict[str, Any]) -> Dict[str, Any]:
    """Render the brand as a Style Dictionary compatible ``{"value": ...}`` tree."""

    def walk(node: Any) -> Any:
        if isinstance(node, dict):
            return {key: walk(value) for key, value in node.items()}
        return {"value": str(node)}

    return {group: walk(value) for group, value in brand.items() if group not in _META_KEYS}


def forge(brand: Dict[str, Any]) -> Dict[str, str]:
    """Produce all output artifacts as ``filename -> file contents`` strings."""
    tokens = flatten(brand)
    return {
        "tokens.css": to_css(tokens),
        "tokens.json": json.dumps(tokens, indent=2, ensure_ascii=False) + "\n",
        "tokens.style-dictionary.json": json.dumps(
            to_style_dictionary(brand), indent=2, ensure_ascii=False
        )
        + "\n",
    }
