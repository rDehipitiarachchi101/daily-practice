"""
Problem:    49. Group Anagrams (https://leetcode.com/problems/group-anagrams/)
Difficulty: Medium
Approach:   Two words are anagrams if their sorted letters match. Keep a list of the sorted words seen so far, and put
            each word in the output group at the same index. A new sorted word starts a new group.
            Not the best solution: searching the list gets slower as it grows. Redo it with a dictionary.
Time:       O(n^2 * k + n * k log k) for n words of up to k letters, since each word may search the whole list
Space:      O(n * k)
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        output = []
        strsSorted = []
        for word in strs:
            sortedWord = sorted(word)
            if sortedWord in strsSorted:
                idx = strsSorted.index(sortedWord)
                output[idx].append(word)
            else:
                strsSorted.append(sortedWord)
                output.append([word])

        return output
