# Count Subarrays with XOR (Medium)
# https://www.geeksforgeeks.org/problems/count-subarray-with-given-xor/1
# Solved 2026-11-29 — Python 3

class Solution:
    def subarrayXor(self, arr, m):
        freq = {0: 1}
        pref = 0
        ans = 0
        for x in arr:
            pref ^= x
            ans += freq.get(pref ^ m, 0)
            freq[pref] = freq.get(pref, 0) + 1
        return ans
