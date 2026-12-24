import importlib.util
from pathlib import Path

import pytest

_SRC = Path(__file__).resolve().parent.parent / "smoke" / "email_164100-941c6435969b4be9ac8a39712f5f200d_1.py"
_spec = importlib.util.spec_from_file_location("email_under_test", _SRC)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
normalize_email = _module.normalize_email


def test_trims_and_lowercases():
    assert normalize_email(" User@Example.COM ") == "user@example.com"


@pytest.mark.parametrize("value", ["", "user", "@example.com", "user@", "a@b@c", "a@@b"])
def test_invalid_email_raises(value):
    with pytest.raises(ValueError):
        normalize_email(value)
