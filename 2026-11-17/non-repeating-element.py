# Non-Repeating Element
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/non-repeating-element3958/1
# Solved: 2026-11-17 | Status: Accepted, 1111/1111 tests | Language: Python 3

from collections import Counter

class Solution:
    def firstNonRepeating(self, arr):
        freq = Counter(arr)
        for x in arr:
            if freq[x] == 1:
                return x
        return 0
