# Single Among Doubles in a Sorted — Medium
# https://www.geeksforgeeks.org/problems/find-the-element-that-appears-once-in-sorted-array0624/1
# Accepted 2026-11-25 (1111/1111 tests), Python 3
class Solution:
    def single(self, arr):
        lo = 0
        hi = len(arr) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if mid % 2 == 1:
                mid -= 1
            if arr[mid] == arr[mid + 1]:
                lo = mid + 2
            else:
                hi = mid
        return arr[lo]
