# Boolean Matrix
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/boolean-matrix-problem-1587115620/1
# Solved: 2026-11-23 (accepted, 1111/1111 test cases)

class Solution:
    def booleanMatrix(self, mat: list[list[int]]) -> None:
        rows = set()
        cols = set()
        for i, row in enumerate(mat):
            for j, val in enumerate(row):
                if val == 1:
                    rows.add(i)
                    cols.add(j)
        for i in rows:
            for j in range(len(mat[0])):
                mat[i][j] = 1
        for j in cols:
            for i in range(len(mat)):
                mat[i][j] = 1
