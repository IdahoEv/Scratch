import pytest

from smoke.slug import slugify


def test_hello_world():
    assert slugify("Hello World") == "hello-world"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a -- b!!c", "a-b-c"),
        ("  --Leading and trailing!--  ", "leading-and-trailing"),
        ("Route 66", "route-66"),
        ("ALLCAPS", "allcaps"),
        ("café au lait", "caf-au-lait"),
        ("K", ""),
        ("", ""),
        ("!!!", ""),
    ],
)
def test_slugify(text, expected):
    assert slugify(text) == expected
