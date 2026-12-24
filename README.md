# monotonic-queue-max-sliding-window

Finding the maximum of every fixed-size sliding window over a
sequence of numbers in O(n) total, built entirely from scratch via
a monotonic deque of indices.

## Decisions worth knowing

- **A deque holds *indices* into the array, kept in an order
  where the corresponding values are always strictly decreasing
  from front to back.** Before appending a new index, every index
  at the back whose value is less than or equal to the new value
  is popped off first - those values can never be the maximum of
  any future window that still contains the new value, since the
  new value is both larger and will remain in the window at least
  as long as the one being discarded.
- **The front of the deque is always the index of the current
  window's maximum**, removed only once it slides out of the
  window's left edge - so reading the maximum is O(1) per window.
- **Each index enters and leaves the deque at most once across
  the whole scan**, which is what keeps total work O(n) rather
  than the O(n*k) of recomputing the maximum of every window
  directly with Python's own `max()`.

## Usage

```python
from monotonic_queue_max_sliding_window import sliding_window_maximum

visitors = [12, 45, 30, 60, 55, 70, 40, 20, 65, 50]
sliding_window_maximum(visitors, window_size=3)
# [45, 60, 60, 70, 70, 70, 65, 65]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a rolling-hourly-
traffic-peak scenario, a strictly decreasing window case (which
exercises the deque-popping logic differently than an increasing
one), degenerate cases, and 100 random arrays and window sizes
matched against a direct `max()`-per-window reference.

- `test_many_random_arrays_and_window_sizes_match_direct_max`
  is the strongest available correctness check - confirming the
  O(n) monotonic-deque approach produces exactly the same maximums
  as the simpler, slower reference, across many random arrays and
  window sizes.

## Known limitations

- Returns an empty list if `window_size` is larger than the
  array, rather than raising, since there is then no valid window
  at all to report a maximum for.
- Values are assumed to support `<=` comparison (as any `int` or
  `float` does); no custom comparator is supported.
