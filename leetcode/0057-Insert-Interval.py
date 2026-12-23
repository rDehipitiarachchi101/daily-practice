"""
Problem:    57. Insert Interval (https://leetcode.com/problems/insert-interval/)
Difficulty: Medium
Approach:   One pass, building a new list. The intervals are already sorted, so each one falls into one of three cases:
            it ends before the new interval starts, so keep it; it starts after the new interval ends, so add the new
            interval and then everything that's left; or they overlap, so stretch the new interval to cover both and
            keep going. If the loop finishes, the new interval belongs at the end.
Time:       O(n), n = number of intervals: one pass through the list
Space:      O(n) for the new list
"""


class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        output = []
        for i, interval in enumerate(intervals):
            # interval ends before the new one starts
            if (newInterval[0] > interval[1]):
                output.append(interval)
            # interval starts after the new one ends, so nothing left can overlap
            elif (newInterval[1] < interval[0]):
                output.append(newInterval)
                return output + intervals[i:]
            # they overlap, so merge them
            else:
                newInterval = [
                    min(newInterval[0], interval[0]),
                    max(newInterval[1], interval[1]),
                ]
        output.append(newInterval)
        return output
