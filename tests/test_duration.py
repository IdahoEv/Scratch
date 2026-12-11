import pytest

from smoke.duration import parse_duration


def test_parse_duration_seconds():
    assert parse_duration("90s") == 90


def test_parse_duration_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


def test_parse_duration_surrounding_whitespace():
    assert parse_duration("  5m  ") == 300


@pytest.mark.parametrize("text", ["", "1x", "30m1h", "١h"])
def test_parse_duration_invalid(text):
    with pytest.raises(ValueError):
        parse_duration(text)
