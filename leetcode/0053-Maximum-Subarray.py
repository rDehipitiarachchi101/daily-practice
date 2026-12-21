"""
Problem:    53. Maximum Subarray (https://leetcode.com/problems/maximum-subarray/)
Difficulty: Medium
Approach:   1D dynamic programming, where dp[i] is the max sum of a subarray that ends at i. The base case is the first
            number. At each step, either add the current number to the previous dp value or start anew with just the
            current number. The answer is the max over all of dp, not the last value, because the best subarray may not
            include the last number. I started with a 2D table, but it does far more work than needed.
Time:       O(n), n = length of nums: one pass to fill dp and one to find its max
Space:      O(n) for the dp table
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # initialize dp table (1D since the problem is big)
        dp = [0] * len(nums)
        # base case
        dp[0] = nums[0]
        i = 1
        # dynamically fill out table
        while (i < len(nums)):
            dp[i] = max(dp[i-1] + nums[i], nums[i])
            i += 1

        # return final answer
        return max(dp)
