# Count Zeros in Sorted
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/count-the-zeros2550/1
# Topics: Arrays, Searching
# Tests passed: 1120/1120

class Solution:
    def countZeroes(self, arr):
        lo, hi = 0, len(arr) - 1
        first_zero = len(arr)
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid] == 0:
                first_zero = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return len(arr) - first_zero
