from importlib import import_module

import pytest

median = import_module("smoke.stats_205521-19a880dfb93a4e018b542857e001e746_4").median


def test_odd_count_returns_middle_value():
    assert median([3, 1, 2]) == 2


def test_even_count_returns_mean_of_middle_values():
    assert median([4, 1, 3, 2]) == 2.5


def test_does_not_mutate_input():
    values = [3, 1, 2]
    median(values)
    assert values == [3, 1, 2]


def test_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        median([])
