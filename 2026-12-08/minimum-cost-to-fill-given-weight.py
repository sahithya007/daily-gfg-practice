# Minimum Cost to Fill Given Weight (Medium)
# https://www.geeksforgeeks.org/problems/minimum-cost-to-fill-given-weight-in-a-bag1956/1
# Solved 2026-12-08 — Python 3

class Solution:
    def minimumCost(self, cost, w):
        INF = float('inf')
        dp = [INF] * (w + 1)
        dp[0] = 0
        # (packet weight, packet cost) for available packets; infinite supply
        items = [(i + 1, c) for i, c in enumerate(cost) if c != -1]
        for weight, c in items:
            for x in range(weight, w + 1):
                if dp[x - weight] + c < dp[x]:
                    dp[x] = dp[x - weight] + c
        return -1 if dp[w] == INF else dp[w]
