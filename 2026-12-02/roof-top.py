# Roof Top (Easy)
# https://www.geeksforgeeks.org/problems/roof-top-1587115621/1
# Solved 2026-12-02 — Python 3

class Solution:
    def maxStep(self, arr):
        best = 0
        cur = 0
        for i in range(1, len(arr)):
            cur = cur + 1 if arr[i] > arr[i-1] else 0
            best = max(best, cur)
        return best
