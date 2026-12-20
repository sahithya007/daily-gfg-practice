# Unique Paths in a Grid (Medium)
# https://www.geeksforgeeks.org/problems/unique-paths-in-a-grid--170647/1
# Solved 2026-12-07 — Python 3

class Solution:
    def uniquePaths(self, grid):
        n = len(grid)
        m = len(grid[0]) if n else 0
        if n == 0 or m == 0 or grid[0][0] == 1 or grid[n - 1][m - 1] == 1:
            return 0
        dp = [0] * m
        dp[0] = 1
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    dp[j] = 0
                elif j > 0:
                    dp[j] += dp[j - 1]
        return dp[m - 1]
