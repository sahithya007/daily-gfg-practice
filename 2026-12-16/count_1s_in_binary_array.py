# Count 1's in binary array (Easy)
# https://www.geeksforgeeks.org/problems/count-1s-in-binary-array-1587115620/1

class Solution:
    def countOnes(self, arr):
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] == 1:
                lo = mid + 1
            else:
                hi = mid
        return lo
