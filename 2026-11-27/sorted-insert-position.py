# Sorted Insert Position (Easy)
# https://www.geeksforgeeks.org/problems/search-insert-position-of-k-in-a-sorted-array/1

import bisect
class Solution:
    def searchInsertK(self, arr, k):
        return bisect.bisect_left(arr, k)
