# Subsequence with Sum K (Medium)
# https://www.geeksforgeeks.org/problems/check-if-there-exists-a-subsequence-with-sum-k/1
# Solved 2026-12-01 — Python 3

class Solution:
    def checkSubsequenceSum(self, arr, k):
        dp = [False] * (k + 1)
        dp[0] = True
        for x in arr:
            for s in range(k, x - 1, -1):
                if dp[s - x]:
                    dp[s] = True
            if dp[k]:
                return True
        return dp[k]
