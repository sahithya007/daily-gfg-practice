# Sorted and Rotated Minimum
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/minimum-element-in-a-sorted-and-rotated-array3611/1
# Solved: 2026-11-16 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def findMin(self, arr):
        lo, hi = 0, len(arr) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] > arr[hi]:
                lo = mid + 1
            else:
                hi = mid
        return arr[lo]
