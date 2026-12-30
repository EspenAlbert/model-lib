from __future__ import annotations

import pytest
from pydantic import BaseModel, ValidationError

from model_lib.serialize.frontmatter import parse_frontmatter, split_frontmatter


class _Meta(BaseModel):
    name: str = "default"


@pytest.mark.parametrize(
    ("text", "frontmatter", "body"),
    [
        ("---\nname: a\n---\n\nbody\n", "name: a", "body\n"),
        ("---\r\nname: a\r\n---\r\nbody", "name: a", "body"),
        ("---  \nname: a\n---", "name: a", ""),
        ("---\n---\nbody", "", "body"),
        ("body\n---\nname: a\n---\n", None, "body\n---\nname: a\n---\n"),
        ("---\nname: a\n", None, "---\nname: a\n"),
        ("---\nname: a\n----\n", None, "---\nname: a\n----\n"),
    ],
)
def test_split_frontmatter(text: str, frontmatter: str | None, body: str) -> None:
    assert split_frontmatter(text) == (frontmatter, body)


def test_parse_frontmatter() -> None:
    assert parse_frontmatter("---\nname: a\n---\n", _Meta) == _Meta(name="a")
    assert parse_frontmatter("---\n---\n", _Meta) == _Meta()
    assert parse_frontmatter("no block", _Meta) is None


def test_parse_frontmatter_raises_on_a_failed_validation() -> None:
    with pytest.raises(ValidationError):
        parse_frontmatter("---\nname: [1]\n---\n", _Meta)
