# Pattern: Binary Search

I reach for this whenever the input is a **sorted** array and I need to find something fast — O(log n) instead of scanning every element. The mental model: keep `left` and `right` pointers marking the current search range, check the middle, and throw away half the range every single step depending on whether the middle is too small or too big.

## Binary Search — 2026-10-30

Given a sorted array and a target, return the target's index, or `-1` if it's not there.

```python
arr = [1, 3, 5, 7, 9, 11, 13, 17, 21, 25]

def binary_search(arr, key):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == key: return mid
        elif arr[mid] < key: left = mid + 1
        else: right = mid - 1
    return -1
```

I first wrote `return -1` indented one level too deep, so it sat *inside* the `while` loop instead of after it. That meant the loop could never actually run more than once — the very first time the middle wasn't a match, it fell straight into the `elif`/`else` branch, adjusted `left` or `right`, and then immediately hit `return -1` on the next line and exited, before the `while` condition ever got a second chance to run. Caught it by tracing `binary_search(arr, 25)` by hand: `mid` lands on `9` first, which isn't `25`, so `left` moves to `5` — and then it returned `-1` right there instead of looping again to actually find `25` at index `9`. Fixed by dedenting `return -1` so it only runs after the loop is completely done, not after every single iteration.

Tested against values that exist (`1`, `13`, `25` — first, middle, and last) and values that don't (`4`, `100`), all correct.

## `mid = left + (right - left) // 2` — why not just `(left + right) // 2`

Both compute the exact same index — the midpoint between `left` and `right`. The longer version avoids integer overflow in languages like Java/C++ where adding two large indices directly can wrap around; Python doesn't have that problem since ints have no fixed size, but it's a habit worth keeping anyway.

## Why `left <= right`, not `left < right`

When `left == right`, there's still exactly one element left to check — the one at that index. Using `<` instead of `<=` would skip checking it and could miss a real match sitting right at the edge of the range.

## Common mistakes I actually hit

- Putting `return -1` inside the loop body instead of after it, so the loop could never run a second pass.

## When I would NOT reach for binary search

- The array isn't sorted and I can't sort it first (e.g. order matters for something else) — binary search's whole trick depends on being able to throw away half the range with certainty, which only works if it's sorted.
- The array is small enough that a linear scan is already fast and clear — binary search adds complexity that isn't worth it under a certain size.
