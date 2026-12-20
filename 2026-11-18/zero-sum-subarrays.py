# Zero Sum Subarrays
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/zero-sum-subarrays1825/1
# Solved: 2026-11-18 | Status: Accepted, 1112/1112 tests | Language: Python 3

class Solution:
    def findSubarray(self, arr):
        freq = {0: 1}
        prefix = 0
        count = 0
        for x in arr:
            prefix += x
            count += freq.get(prefix, 0)
            freq[prefix] = freq.get(prefix, 0) + 1
        return count
