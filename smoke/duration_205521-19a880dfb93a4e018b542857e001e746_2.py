import re

_DURATION_RE = re.compile(r"(?:([0-9]+)h)?(?:([0-9]+)m)?(?:([0-9]+)s)?")
_UNIT_SECONDS = (("h", 3600), ("m", 60), ("s", 1))


def parse_duration(text: str) -> int:
    stripped = text.strip()
    match = _DURATION_RE.fullmatch(stripped) if stripped else None
    if match is None or all(group is None for group in match.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    return sum(
        int(value) * seconds
        for (unit, seconds), value in zip(_UNIT_SECONDS, match.groups())
        if value is not None
    )
