# DP where the subarray ends here

**Date:** 2026-12-21

For the best **contiguous** subarray, let `dp[i]` mean "the best subarray that **ends at** i". Then each number has only two choices: extend the previous one or start over.

```
nums:  -2   1  -3   4  -1   2   1  -5   4
dp:    -2   1  -2   4   3   5   6   1   5
                                ^ answer = max(dp) = 6
```

**1D or 2D?** Count what you need to know to describe a subproblem. Here it's only where the subarray ends, so 1D. A 2D table of every start and end works too, but it has about n² cells.

**Where is the answer?** Read it from what `dp[i]` means:
- "Best that ends **at** i": the best one can end anywhere, so take `max(dp)`.
- "Best using the first i items": the last cell already covers everything, so return `dp[-1]`.

**Less space:** `dp[i]` only needs `dp[i-1]`, so two variables can replace the table. That makes it O(1) space, and it's called Kadane's algorithm.

```python
current = best = nums[0]
for num in nums[1:]:
    current = max(current + num, num)
    best = max(best, current)
return best
```

Used in: [53. Maximum Subarray](../leetcode/0053-Maximum-Subarray.py)
