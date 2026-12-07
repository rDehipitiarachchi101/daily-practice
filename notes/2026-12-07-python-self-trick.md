# The self trick in Python

**Date:** 2026-12-07

If a nested helper needs to change a shared variable, you can store it as an instance attribute on `self` instead of a local variable. Since `self` is passed into the method, any nested helper can read and modify it, with no `nonlocal` keyword required.

```python
class Solution:
    def maxDepth(self, root):
        self.maxheight = 0

        def depth(node):
            if not node:
                return 0
            height = 1 + max(depth(node.left), depth(node.right))
            self.maxheight = max(self.maxheight, height)  # no nonlocal needed
            return height

        depth(root)
        return self.maxheight
```

`self` is also how you call a class method inside itself, so the solution method can be its own recursive helper. Here that means no shared variable at all:

```python
class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
```

- Set the attribute at the start of the method (`self.maxheight = 0`), so an old value doesn't carry over if the method is called again on the same object.
- The other way to share a variable is [nonlocal](2026-12-06-python-nonlocal.md).

Used in: [104. Maximum Depth of Binary Tree](../leetcode/0104-Maximum-Depth-of-Binary-Tree.py) (the second version)
