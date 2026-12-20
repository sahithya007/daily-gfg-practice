# Minimum Operations To Reach 1 (Easy)
# https://www.geeksforgeeks.org/problems/divisor-game-1664432414/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def minOperations(self, n: int) -> int:
        dp = [0] * (n + 1)
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + 1
            d = 2
            while d * d <= i:
                if i % d == 0:
                    dp[i] = min(dp[i], dp[i - d] + 1, dp[i - i // d] + 1)
                d += 1
        return dp[n]
