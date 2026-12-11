import re

_PATTERN = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")


def parse_duration(text: str) -> int:
    match = _PATTERN.fullmatch(text.strip())
    if match is None or match.groups() == (None, None, None):
        raise ValueError(f"invalid duration: {text!r}")
    hours, minutes, seconds = (int(group) if group is not None else 0 for group in match.groups())
    return hours * 3600 + minutes * 60 + seconds
