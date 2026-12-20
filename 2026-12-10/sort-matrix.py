# Sort Matrix (Easy)
# https://www.geeksforgeeks.org/problems/sorted-matrix2333/1

class Solution:
    def sortedMatrix(self, mat):
        values = sorted(value for row in mat for value in row)
        index = 0
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                mat[i][j] = values[index]
                index += 1
        return mat
