# Subarrays with Sum K
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/subarrays-with-sum-k/1
# Solved: 2026-11-18 | Status: Accepted, 1120/1120 tests | Language: Python 3

class Solution:
    def cntSubarrays(self, arr, k):
        freq = {0: 1}
        prefix = 0
        count = 0
        for x in arr:
            prefix += x
            count += freq.get(prefix - k, 0)
            freq[prefix] = freq.get(prefix, 0) + 1
        return count
