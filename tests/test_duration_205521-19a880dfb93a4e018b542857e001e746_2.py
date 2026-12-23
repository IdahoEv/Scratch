import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "smoke"
    / "duration_205521-19a880dfb93a4e018b542857e001e746_2.py"
)
_SPEC = importlib.util.spec_from_file_location("duration_205521_2", _MODULE_PATH)
_duration = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_duration)
parse_duration = _duration.parse_duration


def test_parses_seconds():
    assert parse_duration("90s") == 90


def test_parses_minutes():
    assert parse_duration("5m") == 300


def test_parses_hours():
    assert parse_duration("1h") == 3600


def test_parses_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


def test_allows_skipping_middle_unit():
    assert parse_duration("1h30s") == 3630


def test_parses_all_units():
    assert parse_duration("1h2m3s") == 3723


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
        "2d",
        "1h30m15",
        "١٢s",
        None,
        90,
        b"90s",
    ],
)
def test_rejects_invalid_input(text):
    with pytest.raises(ValueError):
        parse_duration(text)
