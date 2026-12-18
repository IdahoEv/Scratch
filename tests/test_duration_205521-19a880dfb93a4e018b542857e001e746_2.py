import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = (
    Path(__file__).resolve().parent.parent
    / "smoke"
    / "duration_205521-19a880dfb93a4e018b542857e001e746_2.py"
)
_spec = importlib.util.spec_from_file_location("duration_parser", _MODULE_PATH)
assert _spec is not None and _spec.loader is not None
duration = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(duration)
parse_duration = duration.parse_duration


def test_seconds_only():
    assert parse_duration("90s") == 90


def test_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("5m", 300),
        ("2h", 7200),
        ("1h2m3s", 3723),
        ("0s", 0),
        ("  1h30m  ", 5400),
        ("\t15s\n", 15),
    ],
)
def test_valid_durations(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "90",
        "30m1h",
        "5d",
        "1h30",
        "1.5h",
        "-5m",
        "abc",
        "1h 30m",
        "٩٠s",
        "١h",
    ],
)
def test_invalid_durations_raise(text):
    with pytest.raises(ValueError):
        parse_duration(text)
