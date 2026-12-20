# Sort by Decreasing Frequency
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/sorting-elements-of-an-array-by-frequency-1587115621/1
# Solved: 2026-11-17 | Status: Accepted, 1110/1110 tests | Language: Python 3

from collections import Counter

class Solution:
    def sortByFreq(self, arr: list[int]) -> list[int]:
        freq = Counter(arr)
        return sorted(arr, key=lambda x: (-freq[x], x))
