# Optimal Strategy for Game (Medium)
# https://www.geeksforgeeks.org/problems/optimal-strategy-for-a-game-1587115620/1
# Solved 2026-11-28 — Python 3

class Solution:
    def maximumAmount(self, arr: list[int]) -> int:
        n = len(arr)
        if n == 0:
            return 0
        total = sum(arr)
        dp = arr[:]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i] = max(arr[i] - dp[i + 1], arr[j] - dp[i])
        return (total + dp[0]) // 2
