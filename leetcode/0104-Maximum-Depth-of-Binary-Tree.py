"""
Problem:    104. Maximum Depth of Binary Tree (https://leetcode.com/problems/maximum-depth-of-binary-tree/)

Difficulty: Easy
Approach:   Make a method that takes in a tree node. If the node is null, return 0. If not, take the max of the left and right depths, add 1, and return it. The tracker variable uses nonlocal instead of the self. trick.
Time:       O(n)
Space:      O(height) for the call stack: O(log n) for a balanced tree, O(n) worst case (skewed tree)
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        maxheight = 0
        def depthCheck(node):
            #non-local trick
            nonlocal maxheight
            if(not node):
                return 0
            currmax = 1 + max(depthCheck(node.left), depthCheck(node.right))
            maxheight = max(currmax, maxheight)
            return currmax
        
        depthCheck(root)
        return maxheight


"""
Solution 2: use self to call the method inside itself

Approach:   self is used when you call a class method inside itself, so maxDepth can be its own recursive helper. Each call returns the depth of its subtree, so there is no shared variable to track.
Time:       O(n)
Space:      O(n) worst case (skewed tree), O(log n) for a balanced tree

The self. trick: when a nested helper does need a shared variable, store it as an instance attribute (self.maxheight) instead of a local variable. The helper can read and modify it through self, no nonlocal keyword required.
"""


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
