"""
Problem:    876. Middle of the Linked List (https://leetcode.com/problems/middle-of-the-linked-list/)

Difficulty: Easy
Approach:   Loop through the list with 2 pointers. Advance the first one every step, and advance the second one each time the first has moved twice (using mod). At the end, check if there is a difference between the floor division and the ceiling division of the length. If there is, the midpoint has to move up by one.
Time:       O(n)
Space:      O(1), just two pointers on the original list
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        length = 0
        curr = midcurr = head
        if (not head.next):
            return head
        while(curr.next):
            length += 1
            curr = curr.next
            if (length % 2 == 0):
                midcurr = midcurr.next
        if (length // 2 < math.ceil(length / 2)):
            midcurr = midcurr.next
        return midcurr
