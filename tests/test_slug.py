import pytest

from smoke.slug import slugify


def test_hello_world():
    assert slugify("Hello World") == "hello-world"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("ABC Def", "abc-def"),
        ("a -- b", "a-b"),
        ("  --hello!!  ", "hello"),
        ("v2 release 10", "v2-release-10"),
        ("", ""),
        ("!!! ---", ""),
        ("café au lait", "caf-au-lait"),
        ("१२३", ""),
        ("İstanbul", "stanbul"),
        ("\u212a", ""),
    ],
)
def test_slugify_cases(text, expected):
    assert slugify(text) == expected
