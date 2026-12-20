# Implement Upper Bound (Easy)
# https://www.geeksforgeeks.org/problems/implement-upper-bound/1

class Solution:
    def upperBound(self, arr, target):
        low, high = 0, len(arr)
        while low < high:
            mid = (low + high) // 2
            if arr[mid] <= target:
                low = mid + 1
            else:
                high = mid
        return low
