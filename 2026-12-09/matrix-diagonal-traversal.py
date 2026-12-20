# Matrix Diagonal Traversal (Easy)
# https://www.geeksforgeeks.org/problems/print-diagonally4331/1
# Solved 2026-12-09 — Python 3

class Solution:
    def diagView(self, mat):
        n = len(mat)
        if n == 0:
            return []
        m = len(mat[0])
        ans = []
        for s in range(n + m - 1):
            for i in range(max(0, s - m + 1), min(n, s + 1)):
                ans.append(mat[i][s - i])
        return ans
