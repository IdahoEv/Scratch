import re

# str.format_map would also interpret {a.b}, {a[0]} and {a:>5}
_TOKEN = re.compile(r"\{\{|\}\}|\{([^{}]*)\}")


def render(template: str, values: dict[str, str]) -> str:
    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key is None:
            return match.group(0)[0]
        return values[key]

    return _TOKEN.sub(replace, template)
