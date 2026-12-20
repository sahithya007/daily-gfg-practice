# Count Ways with 3, 5 and 10 (Easy)
# https://www.geeksforgeeks.org/problems/reach-a-given-score-1587115621/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def countWays(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        for coin in (3, 5, 10):
            for s in range(coin, n + 1):
                dp[s] += dp[s - coin]
        return dp[n]
