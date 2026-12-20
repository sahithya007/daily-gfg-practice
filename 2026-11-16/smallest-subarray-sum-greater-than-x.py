# Smallest Subarray Sum Greater Than x
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/smallest-subarray-with-sum-greater-than-x5651/1
# Solved: 2026-11-16 | Status: Accepted, 1112/1112 tests | Language: Python 3

class Solution:
    def smallestSubWithSum(self, x, arr):
        n = len(arr)
        ans = n + 1
        s = 0
        left = 0
        for right, val in enumerate(arr):
            s += val
            while s > x:
                ans = min(ans, right - left + 1)
                s -= arr[left]
                left += 1
        return 0 if ans == n + 1 else ans
