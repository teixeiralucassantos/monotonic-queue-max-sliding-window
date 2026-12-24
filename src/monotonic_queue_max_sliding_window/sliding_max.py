"""Finding the maximum of every fixed-size sliding window over a
sequence of numbers in O(n) total, built from scratch via a
monotonic deque of indices - avoiding the O(n*k) cost of scanning
every window directly."""

from __future__ import annotations

from collections import deque

__all__ = ["sliding_window_maximum"]


def sliding_window_maximum(values: list[int], window_size: int) -> list[int]:
    """Returns the maximum of every contiguous window of
    `window_size` elements in `values`, in order.

    A deque holds *indices* into `values`, kept in an order where
    the corresponding values are always strictly decreasing from
    front to back - "monotonic" in that sense. Before appending a
    new index, every index at the back whose value is less than or
    equal to the new value is popped off first: those values can
    never be the maximum of any future window that still contains
    the new value, since the new value is both larger and will
    stay in the window at least as long. This means the front of
    the deque is always the index of the current window's maximum
    - it is removed only once it slides out of the window's left
    edge. Each index enters and leaves the deque at most once
    across the whole scan, which is what keeps the total work
    O(n) rather than O(n*k).
    """
    if window_size <= 0:
        raise ValueError("window_size must be positive")
    if window_size > len(values):
        return []

    index_deque: deque[int] = deque()
    maximums = []

    for i, value in enumerate(values):
        while index_deque and values[index_deque[-1]] <= value:
            index_deque.pop()
        index_deque.append(i)

        if index_deque[0] <= i - window_size:
            index_deque.popleft()

        if i >= window_size - 1:
            maximums.append(values[index_deque[0]])

    return maximums
