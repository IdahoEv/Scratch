import importlib.util
from pathlib import Path

import pytest

_MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "smoke"
    / "csvline_164100-941c6435969b4be9ac8a39712f5f200d_2.py"
)
_SPEC = importlib.util.spec_from_file_location("csvline_164100_2", _MODULE_PATH)
_csvline = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_csvline)
parse_csv_line = _csvline.parse_csv_line


def test_parses_quoted_commas_and_escaped_quotes():
    assert parse_csv_line('a,"b,c","d""e"') == ["a", "b,c", 'd"e']


def test_rejects_unclosed_quoted_field():
    with pytest.raises(ValueError):
        parse_csv_line('a,"b,c')
