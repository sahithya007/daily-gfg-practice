# Implement Lower Bound
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/implement-lower-bound/1
# Solved: 2026-11-23 (accepted, 1111/1111 test cases)

class Solution:
    def lowerBound(self, arr, target):
        from bisect import bisect_left
        return bisect_left(arr, target)
