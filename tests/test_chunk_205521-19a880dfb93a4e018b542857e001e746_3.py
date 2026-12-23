from importlib import import_module

import pytest

chunk = import_module("smoke.chunk_205521-19a880dfb93a4e018b542857e001e746_3").chunk


def test_splits_six_items_into_pairs():
    assert chunk([1, 2, 3, 4, 5, 6], 2) == [[1, 2], [3, 4], [5, 6]]


def test_keeps_remainder_in_last_chunk():
    assert chunk(["a", "b", "c"], 2) == [["a", "b"], ["c"]]


def test_returns_no_chunks_for_empty_input():
    assert chunk([], 2) == []


@pytest.mark.parametrize("size", [0, -1])
def test_rejects_nonpositive_sizes(size):
    with pytest.raises(ValueError):
        chunk([1], size)
