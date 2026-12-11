from smoke.duration import parse_duration


def test_parse_duration_seconds():
    assert parse_duration("90s") == 90


def test_parse_duration_hours_and_minutes():
    assert parse_duration("1h30m") == 5400
