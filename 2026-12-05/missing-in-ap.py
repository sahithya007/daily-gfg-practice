# Missing in AP (Medium)
# https://www.geeksforgeeks.org/problems/missing-element-of-ap2228/1
# Solved 2026-12-05 — Python 3

class Solution:
    def findMissing(self, arr):
        n = len(arr)
        if n == 1:
            return arr[0]
        diffs = [arr[i + 1] - arr[i] for i in range(n - 1)]
        d = min(diffs, key=abs)
        if d == 0:
            return arr[0]
        expected = arr[0]
        for x in arr:
            if x != expected:
                return expected
            expected += d
        return expected
