"""
Problem:    543. Diameter of Binary Tree (https://leetcode.com/problems/diameter-of-binary-tree/)

Difficulty: Easy
Approach:   Make a separate depth function that takes in a node and finds the height of its left and right subtrees. If left + right is higher than a tracker variable, update the tracker. The longest path can sit entirely in the left subtree, entirely in the right, or go across a node, so every node gets checked.
Time:       O(n)
Space:      O(log n) for a balanced tree, O(n) worst case (skewed tree)
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxDist = 0
        def depth(node: Optional[TreeNode]) -> int:
            nonlocal maxDist
            if not node:
                return 0
            
            left = depth(node.left)
            right = depth(node.right)
            maxDist = max(maxDist, left + right)
            return max(left, right) + 1

        depth(root)
        return maxDist
