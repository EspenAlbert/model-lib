"""Markdown frontmatter: a YAML block between `---` lines at the top of a text."""

from __future__ import annotations

import re
from typing import NamedTuple, TypeVar

from model_lib.serialize.parse import parse_model

T = TypeVar("T")

_FRONTMATTER = re.compile(r"\A---[ \t]*\r?\n(?P<frontmatter>.*?)(?<=\n)---[ \t]*(?:\r?\n|\Z)", re.DOTALL)


class FrontmatterSplit(NamedTuple):
    frontmatter: str | None  # None when the text has no block; "" when the block is empty
    body: str


def split_frontmatter(text: str) -> FrontmatterSplit:
    """The YAML block and the body after it, without the body's leading blank lines.

    A text without a complete block comes back unchanged as the body.
    """
    if not (match := _FRONTMATTER.match(text)):
        return FrontmatterSplit(None, text)
    return FrontmatterSplit(match.group("frontmatter").rstrip("\r\n"), text[match.end() :].lstrip("\r\n"))


def parse_frontmatter(text: str, t: type[T]) -> T | None:
    """The block parsed as `t`; None without a block. Invalid YAML or a failed validation raises."""
    frontmatter = split_frontmatter(text).frontmatter
    if frontmatter is None:
        return None
    return parse_model(frontmatter.strip() or "{}", t=t, format="yaml")
