# Slow and fast pointers

**Date:** 2026-12-06

After solving [876. Middle of the Linked List](../leetcode/0876-Middle-of-the-Linked-List.py) by counting steps with mod, I found an alternative that uses a slow and a fast pointer. Slow moves one node at a time and fast moves two, so when fast reaches the end, slow is at the middle. No counting needed.

```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

The same idea can also be used for Floyd's cycle detection ([141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)). If the list has a cycle, fast eventually laps slow and they meet. If it doesn't, fast reaches the end.

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

Both are O(n) time and O(1) space.
