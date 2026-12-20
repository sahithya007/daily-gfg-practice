# Row with Minimum 1s (Easy)
# https://www.geeksforgeeks.org/problems/row-with-minimum-number-of-1s5430/1
# Solved 2026-12-07 — Python 3

class Solution:
    def minRow(self, mat: list[list[int]]) -> int:
        return min(range(len(mat)), key=lambda i: sum(mat[i])) + 1
