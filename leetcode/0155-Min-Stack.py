"""
Problem:    155. Min Stack (https://leetcode.com/problems/min-stack/)
Difficulty: Medium
Approach:   Each item on the stack carries a "sticky note" with the min value so far, stored as (value, min so far).
            Removed values always come off the top, so when the min is popped, the item below still has the min from
            before it. My first try called min() on the whole list in getMin, which timed out.
Time:       O(1) for every operation: push compares two values, the rest only touch the top of the list
Space:      O(n), n = number of items: each one stores one extra value
"""


class MinStack:
    # A Python list works as the stack; index -1 is the top

    def __init__(self):
        self.MinStack = []

    def push(self, value: int) -> None:
        if not self.MinStack:
            current_min = value
        else:
            current_min = min(value, self.MinStack[-1][1])
        self.MinStack.append((value, current_min))

    def pop(self) -> None:
        self.MinStack.pop()

    def top(self) -> int:
        return self.MinStack[-1][0]

    def getMin(self) -> int:
        return self.MinStack[-1][1]
