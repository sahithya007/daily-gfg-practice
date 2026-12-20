# Transpose of Matrix
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/transpose-of-matrix-1587115621/1
# Topic: Matrix
# Tests passed: 1112/1112

class Solution:
    def transpose(self, mat):
        return [[mat[j][i] for j in range(len(mat))] for i in range(len(mat[0]))]
