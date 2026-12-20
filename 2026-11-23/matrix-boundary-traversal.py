# Matrix Boundary Traversal
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/boundary-traversal-of-matrix-1587115620/1
# Solved: 2026-11-23 (accepted, 1113/1113 test cases)

class Solution:
    def boundaryTraversal(self, mat: list[list[int]]) -> list[int]:
        n = len(mat)
        m = len(mat[0])
        res = []
        if n == 1:
            return mat[0][:]
        if m == 1:
            return [mat[i][0] for i in range(n)]
        res.extend(mat[0])
        for i in range(1, n - 1):
            res.append(mat[i][m - 1])
        res.extend(reversed(mat[n - 1]))
        for i in range(n - 2, 0, -1):
            res.append(mat[i][0])
        return res
