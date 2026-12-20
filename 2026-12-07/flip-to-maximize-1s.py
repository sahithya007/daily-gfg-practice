# Flip to Maximize 1s (Medium)
# https://www.geeksforgeeks.org/problems/flip-bits0240/1
# Solved 2026-12-07 — Python 3

class Solution:
    def maxOnes(self, arr):
        total = sum(arr)
        best = cur = 0
        for x in arr:
            cur += 1 if x == 0 else -1
            if cur < 0:
                cur = 0
            if cur > best:
                best = cur
        return total + best
