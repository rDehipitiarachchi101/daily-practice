# Binary search problems

**Date:** 2026-12-13

Binary search isn't only for finding a value in a sorted array. You can also binary search **on the answer**: when the question asks for the smallest (or largest) value that works, and every value past it also works, the answers form a sorted yes/no line you can search.

```
speed:  1   2   3   4   5   6 ...
works?  no  no  no  yes yes yes   <- find the first yes
```

**How to spot one:**
- "Find the minimum speed / capacity / time / size such that ..."
- You can write a quick `works(x)` check, but you can't solve for x directly.
- If x works, anything bigger works too (or smaller, for a "maximum" question).

**Template (first value that works):**

```python
left, right = lowest_possible, highest_possible
while left < right:
    mid = (left + right) // 2
    if works(mid):
        right = mid        # mid might be the answer, keep it
    else:
        left = mid + 1     # mid fails, so the answer is above it
return left                # left == right: the tightest bound
```

- `while left < right` with `right = mid` and `left = mid + 1` always ends with `left == right`, so either one is the answer.
- To find the **last** value that works, flip it: `left = mid` on a yes, `right = mid - 1` on a no, and use `mid = (left + right + 1) // 2` so the loop doesn't get stuck.
- Classic array search (find target or return -1) uses `while left <= right` and `right = mid - 1` instead.
- **Time:** O(log(range) x cost of one check). For Koko that's O(n log m).

**Picking the bounds:** use the smallest answer that could ever work and the largest you'd ever need. For Koko: eating 1 banana an hour, up to the largest pile (at that speed every pile takes 1 hour).

**Other problems like this:** 1011 Capacity To Ship Packages Within D Days, 410 Split Array Largest Sum, 1482 Minimum Number of Days to Make m Bouquets, 69 Sqrt(x).

Used in: [875. Koko Eating Bananas](../leetcode/0875-Koko-Eating-Bananas.py)
