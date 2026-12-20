# Largest Square of 1s in Matrix — Medium
# https://www.geeksforgeeks.org/problems/largest-square-formed-in-a-matrix0806/1
# Accepted 2026-11-25 (1115/1115 tests), Python 3
class Solution:
    def maxSquare(self, mat):
        if not mat or not mat[0]:
            return 0
        n = len(mat)
        m = len(mat[0])
        best = 0
        for i in range(n):
            for j in range(m):
                if mat[i][j] == 1:
                    if i == 0 or j == 0:
                        cur = 1
                    else:
                        cur = 1 + min(mat[i-1][j], mat[i][j-1], mat[i-1][j-1])
                        mat[i][j] = cur
                    if cur > best:
                        best = cur
        return best
