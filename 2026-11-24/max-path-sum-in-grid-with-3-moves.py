# Max Path Sum in Grid with 3 Moves — Medium
# https://www.geeksforgeeks.org/problems/path-in-matrix3805/1
# Accepted 2026-11-24 (1115/1115 tests), Python 3
class Solution:
    def maximumPath(self, mat: list[list[int]]) -> int:
        # code here
        n = len(mat)
        m = len(mat[0])
        dp = [row[:] for row in mat]
        for i in range(1, n):
            for j in range(m):
                best = dp[i - 1][j]
                if j > 0:
                    best = max(best, dp[i - 1][j - 1])
                if j + 1 < m:
                    best = max(best, dp[i - 1][j + 1])
                dp[i][j] += best
        return max(dp[-1])
