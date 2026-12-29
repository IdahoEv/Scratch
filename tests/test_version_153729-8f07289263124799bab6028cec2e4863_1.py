from importlib import util
from pathlib import Path

import pytest

_MODULE_PATH = (
    Path(__file__).resolve().parent.parent
    / "smoke"
    / "version_153729-8f07289263124799bab6028cec2e4863_1.py"
)
_spec = util.spec_from_file_location("version_comparator", _MODULE_PATH)
module = util.module_from_spec(_spec)
_spec.loader.exec_module(module)
compare_versions = module.compare_versions


def test_returns_minus_one_when_left_is_less():
    assert compare_versions("1.2.3", "1.10.0") == -1


def test_returns_one_when_left_is_greater():
    assert compare_versions("2.0", "1.9.9") == 1


def test_missing_trailing_components_count_as_zero():
    assert compare_versions("1.2", "1.2.0") == 0
    assert compare_versions("1.2.0.0", "1.2") == 0


def test_equal_versions_return_zero():
    assert compare_versions("1.2.3", "1.2.3") == 0


def test_numeric_components_compare_as_integers():
    assert compare_versions("1.2.4", "1.2.3") == 1
    assert compare_versions("01.02", "1.2") == 0


def test_unicode_decimal_digits_compare_as_integers():
    assert compare_versions("١.٢", "1.2") == 0


@pytest.mark.parametrize(
    "version",
    ["", "1..2", "1.2.", ".1.2", "1.a.2", "-1.2", "1.2.-3", "1. 2", "1.2.x", "1.²"],
)
def test_invalid_components_raise_value_error(version):
    with pytest.raises(ValueError):
        compare_versions(version, "1.0")
    with pytest.raises(ValueError):
        compare_versions("1.0", version)
