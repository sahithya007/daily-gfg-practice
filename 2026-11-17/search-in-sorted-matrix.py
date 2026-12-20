# Search in Sorted Matrix
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/search-in-a-matrix-1587115621/1
# Solved: 2026-11-17 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def searchMatrix(self, mat, x):
        if not mat or not mat[0]:
            return False
        rows, cols = len(mat), len(mat[0])
        lo, hi = 0, rows * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = mat[mid // cols][mid % cols]
            if val == x:
                return True
            if val < x:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
