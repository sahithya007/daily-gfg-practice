# Unique BSTs (Medium)
# https://www.geeksforgeeks.org/problems/unique-bsts-1587115621/1
# Solved 2026-12-06 — Python 3

class Solution:
    def numTrees(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                dp[i] += dp[j - 1] * dp[i - j]
        return dp[n]
