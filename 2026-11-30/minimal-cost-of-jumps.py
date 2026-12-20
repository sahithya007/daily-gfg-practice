# Minimal Cost of Jumps (Medium)
# https://www.geeksforgeeks.org/problems/minimal-cost/1
# Solved 2026-11-30 — Python 3

class Solution:
    def minimizeCost(self, k, arr):
        n = len(arr)
        dp = [0] * n
        for i in range(1, n):
            dp[i] = min(dp[j] + abs(arr[i] - arr[j]) for j in range(max(0, i - k), i))
        return dp[n - 1] if n else 0
