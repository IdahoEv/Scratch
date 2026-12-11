import re

_PATTERN = re.compile(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")


def parse_duration(text: str) -> int:
    if not isinstance(text, str):
        raise ValueError(f"invalid duration: {text!r}")

    stripped = text.strip()
    match = _PATTERN.fullmatch(stripped)
    if match is None or match.groups() == (None, None, None):
        raise ValueError(f"invalid duration: {text!r}")

    hours, minutes, seconds = (int(group) if group is not None else 0 for group in match.groups())
    return hours * 3600 + minutes * 60 + seconds
