# Kth Smallest in Matrix (Medium)
# https://www.geeksforgeeks.org/problems/kth-element-in-matrix/1
# Solved 2026-12-07 — Python 3

class Solution:
    def kthSmallest(self, mat, k):
        return sorted(x for row in mat for x in row)[k - 1]
