# Nth Catalan Number
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/nth-catalan-number0817/1
# Topic: Dynamic Programming, Mathematics
# Tests passed: 19/19

class Solution:
    def findCatalan(self, n):
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            total = 0
            for j in range(i):
                total += dp[j] * dp[i - 1 - j]
            dp[i] = total
        return dp[n]
