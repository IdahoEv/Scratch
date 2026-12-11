import pytest

from smoke.slug import slugify


def test_hello_world():
    assert slugify("Hello World") == "hello-world"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a  --  b", "a-b"),
        ("  Hi!  ", "hi"),
        ("Café Ünïcode", "caf-n-code"),
        ("Python 3.12", "python-3-12"),
        ("", ""),
        ("!!!", ""),
    ],
)
def test_slugify_cases(text, expected):
    assert slugify(text) == expected
