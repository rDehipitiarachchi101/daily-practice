"""
Problem:    383. Ransom Note (https://leetcode.com/problems/ransom-note/)

Difficulty: Easy
Approach:   Count the letters in both strings with Counter from collections, then loop over the ransom note's letters. If a letter isn't in the magazine, or the ransom note needs more of it than the magazine has, return False. If the loop finishes, return True.
Time:       O(n + m)
Space:      O(n + m) as a loose upper bound, but really O(1): the counters hold at most 26 lowercase letters each
"""


from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransom = Counter(ransomNote)
        magDupe = Counter(magazine)
        for key in ransom:
            if key not in magDupe or ransom[key] > magDupe[key]:
                return False
        return True
