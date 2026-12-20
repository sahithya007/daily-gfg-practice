# Max Occured in n Ranges (Medium)
# https://www.geeksforgeeks.org/problems/maximum-occured-integer4602/1
# Solved 2026-12-02 — Python 3

from itertools import accumulate
class Solution:
    def maxOccured(self, L, R):
        mx = max(R) if R else 0
        diff = [0] * (mx + 2)
        for a, b in zip(L, R):
            diff[a] += 1
            diff[b + 1] -= 1
        pref = list(accumulate(diff))
        return pref.index(max(pref))
