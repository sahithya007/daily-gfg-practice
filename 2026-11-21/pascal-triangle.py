# Pascal Triangle
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/pascal-triangle0652/1
# Topics: Arrays, Recursion
# Tests passed: 30/30

class Solution:
    def nthRowOfPascalTriangle(self, n):
        row = [1]
        for k in range(1, n):
            row.append(row[-1] * (n - k) // k)
        return row
