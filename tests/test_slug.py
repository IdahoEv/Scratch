import pytest

from smoke.slug import slugify


def test_hello_world():
    assert slugify("Hello World") == "hello-world"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a  --  b", "a-b"),
        ("  !Hi!  ", "hi"),
        ("Route 66", "route-66"),
        ("café au lait", "caf-au-lait"),
        ("K", ""),
    ],
)
def test_slugify_cases(text, expected):
    assert slugify(text) == expected


@pytest.mark.parametrize("text", ["", "!!!", " - _ "])
def test_empty_or_punctuation_only(text):
    assert slugify(text) == ""
