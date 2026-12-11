import pytest

from smoke.duration import parse_duration


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("90s", 90),
        ("5m", 300),
        ("1h", 3600),
        ("1h30m", 5400),
        ("1h30m15s", 5415),
        ("2m15s", 135),
        ("1h15s", 3615),
        ("0s", 0),
        (" 90s ", 90),
        ("\t1h30m\n", 5400),
    ],
)
def test_parse_duration_valid(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "10",
        "10x",
        "1d",
        "1h30x",
        "30m1h",
        "1s30m",
        "h",
        "1h30",
        "-5m",
        "1.5h",
        "1hh",
        "1h 30m",
        "abc",
        "١٢s",
        "１h",
        90,
        None,
    ],
)
def test_parse_duration_invalid(text):
    with pytest.raises(ValueError):
        parse_duration(text)
