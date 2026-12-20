# Sort by Absolute Difference (Medium)
# https://www.geeksforgeeks.org/problems/sort-by-absolute-difference-1587115621/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def rearrange(self, arr, x):
        arr.sort(key=lambda v: abs(v - x))
        return arr
