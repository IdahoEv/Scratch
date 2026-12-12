import pytest

from smoke.duration import parse_duration


def test_parses_seconds():
    assert parse_duration("90s") == 90


def test_parses_minutes():
    assert parse_duration("5m") == 300


def test_parses_hours():
    assert parse_duration("1h") == 3600


def test_parses_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


def test_parses_days():
    assert parse_duration("2d") == 172800


def test_parses_ten_days():
    assert parse_duration("10d") == 864000


def test_parses_days_hours_minutes_seconds():
    assert parse_duration("1d2h3m4s") == 93784


def test_allows_skipping_middle_unit():
    assert parse_duration("1h30s") == 3630


def test_ignores_surrounding_whitespace():
    assert parse_duration("  90s  ") == 90


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "s",
        "30m1h",
        "1.5h",
        "-90s",
        "90 s",
        "90sec",
        "١٢s",
    ],
)
def test_rejects_invalid_input(text):
    with pytest.raises(ValueError):
        parse_duration(text)
