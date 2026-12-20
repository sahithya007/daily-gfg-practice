# Ceil in Sorted Array (Easy)
# https://www.geeksforgeeks.org/problems/ceil-in-a-sorted-array/1

class Solution:
    def findCeil(self, arr, x):
        lo, hi = 0, len(arr) - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid] >= x:
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return ans
