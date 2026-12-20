# Longest Subarray Sum Divisible by K — Medium
# https://www.geeksforgeeks.org/problems/longest-subarray-with-sum-divisible-by-k1259/1
# Accepted 2026-11-25 (1123/1123 tests), Python 3
class Solution:
    def longestSubarrayDivK(self, arr, k):
        first = {0: -1}
        pref = 0
        best = 0
        for i, x in enumerate(arr):
            pref = (pref + x) % k
            if pref in first:
                best = max(best, i - first[pref])
            else:
                first[pref] = i
        return best
