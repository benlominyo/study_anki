from __future__ import annotations

import re

TIER2_PALETTE: dict[str, dict[str, str]] = {
    "blue": {"foreground": "#255d8c", "background": "#eaf2fb"},
    "red": {"foreground": "#b00000", "background": "#fdeceb"},
    "green": {"foreground": "#2e7d73", "background": "#eaf6f1"},
    "lightblue": {"foreground": "#7bbddc", "background": "#eaf2fb"},
    "pink": {"foreground": "#c65b7c", "background": "#fdf0f4"},
    "orange": {"foreground": "#d9822b", "background": "#fff1e4"},
    "purple": {"foreground": "#7a4fb0", "background": "#f2ecfb"},
    "teal": {"foreground": "#5aa6a1", "background": "#edf9f7"},
}

SPAN_OPEN_TAG_PATTERN = re.compile(r"<span\b(?:[^\"'<>]|\"[^\"]*\"|'[^']*')*>", re.IGNORECASE | re.DOTALL)
_CLASS_ATTRIBUTE_PATTERN = re.compile(
    r"(?<=\s)class\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s\"'=<>`]+))",
    re.IGNORECASE | re.DOTALL,
)


def span_class_attribute(tag: str) -> tuple[str, int, int] | None:
    """Return an actual span class attribute and its value offsets in the tag."""
    match = _CLASS_ATTRIBUTE_PATTERN.search(tag)
    if match is None:
        return None
    for group in (1, 2, 3):
        if match.group(group) is not None:
            return match.group(group), match.start(group), match.end(group)
    return None
