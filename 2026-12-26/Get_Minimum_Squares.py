# Get Minimum Squares (Medium)
# https://www.geeksforgeeks.org/problems/get-minimum-squares0538/1
class Solution:
    def minSquares(self, n):
        dp = list(range(n + 1))
        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]
