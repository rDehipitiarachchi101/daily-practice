"""
Problem:    733. Flood Fill (https://leetcode.com/problems/flood-fill/description/?envType=problem-list-v2&envId=ns8sf4cr)

Difficulty: Easy
Approach:   Use dfs recursion + visited set to check adjacent squares and update if equal to original sr, sc color. If original sr, sc square is equal to input color then just return image.
Time:       O(m * n)
Space:      O(m * n)
"""


class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        visited = set()
        start = image[sr][sc]
        if (start == color):
            return image
        def dfs(h, l, color):
            if(l < 0 or l >= len(image[0]) or h < 0 or h >= len(image)):
                return None
            if((h, l) in visited):
                return None
            elif (image[h][l] == start):
                image[h][l] = color
                visited.add((h, l))
                dfs(h + 1, l, color)
                dfs(h - 1, l, color)
                dfs(h, l + 1, color)
                dfs(h, l - 1, color)
                return None
        
        dfs(sr, sc, color)
        return image
        
