"""
Problem:    875. Koko Eating Bananas (https://leetcode.com/problems/koko-eating-bananas/)

Difficulty: Medium
Approach:   Binary search on the eating speed. The two bounds are eating 1 banana an hour (slowest) and eating the
            whole largest pile in an hour (fastest). Check the mid speed: if the hours it takes are more than h, it's
            too slow, so move left up past mid; otherwise mid works, so pull right down to mid. Keep tightening until
            left == right. That's the tightest bound, so return left (right works too).
Time:       O(n log m), n = number of piles, m = the largest pile: log m checks, each summing the whole array
Space:      O(1)
"""
import math
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        tothours = 0
        while (left < right):
            mid = (left + right) // 2
            tothours = sum(math.ceil(p / mid) for p in piles)
            if tothours > h:
                left = mid + 1
            
            else:
                right = mid
        return left
