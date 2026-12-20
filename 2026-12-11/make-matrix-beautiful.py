# Make Matrix Beautiful (Medium)
# https://www.geeksforgeeks.org/problems/make-matrix-beautiful-1587115620/1

class Solution:
    def balanceSums(self, mat):
        row_sums = [sum(row) for row in mat]
        col_sums = [sum(column) for column in zip(*mat)]
        target = max(max(row_sums), max(col_sums))
        return sum(target - value for value in row_sums)
