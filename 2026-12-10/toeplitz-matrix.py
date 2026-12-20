# Toeplitz Matrix (Easy)
# https://www.geeksforgeeks.org/problems/toeplitz-matrix/1

class Solution:
    def isToeplitz(self, mat):
        for i in range(1, len(mat)):
            for j in range(1, len(mat[i])):
                if mat[i][j] != mat[i - 1][j - 1]:
                    return False
        return True
