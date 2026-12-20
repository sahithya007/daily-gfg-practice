# Sum of upper and lower triangles (Easy)
# https://www.geeksforgeeks.org/problems/sum-of-upper-and-lower-triangles-1587115621/1

class Solution:
    def sumTriangles(self, mat):
        upper = 0
        lower = 0
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                if j >= i:
                    upper += mat[i][j]
                if j <= i:
                    lower += mat[i][j]
        return [upper, lower]
