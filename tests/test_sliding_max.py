import random

import pytest

from monotonic_queue_max_sliding_window import sliding_window_maximum


def _brute_force(values, k):
    if k > len(values):
        return []
    return [max(values[i : i + k]) for i in range(len(values) - k + 1)]


class TestSlidingWindowMaximum:
    def test_a_classic_example(self):
        values = [1, 3, -1, -3, 5, 3, 6, 7]
        assert sliding_window_maximum(values, 3) == [3, 3, 5, 5, 6, 7]

    def test_a_window_size_of_one_returns_each_value_itself(self):
        assert sliding_window_maximum([1], 1) == [1]

    def test_a_window_covering_the_entire_array(self):
        assert sliding_window_maximum([9, 11], 2) == [11]

    def test_a_decreasing_window(self):
        assert sliding_window_maximum([4, -2], 2) == [4]

    def test_a_window_larger_than_the_array_returns_empty(self):
        assert sliding_window_maximum([1, 2, 3], 5) == []

    def test_a_non_positive_window_size_raises(self):
        with pytest.raises(ValueError):
            sliding_window_maximum([1, 2, 3], 0)

    def test_duplicate_maximums_across_the_window(self):
        values = [5, 5, 5, 1, 5, 5]
        assert sliding_window_maximum(values, 3) == _brute_force(values, 3)


class TestRandomStressAgainstBuiltinMax:
    def test_many_random_arrays_and_window_sizes_match_direct_max(self):
        """The core correctness property: the O(n) monotonic-
        deque approach must match an independent, straightforward
        (if O(n*k)) reference that calls Python's own max()
        directly on each window, across many random arrays and
        window sizes."""
        rng = random.Random(1)
        for _ in range(100):
            n = rng.randint(1, 30)
            values = [rng.randint(-50, 50) for _ in range(n)]
            k = rng.randint(1, n)
            assert sliding_window_maximum(values, k) == _brute_force(values, k)
