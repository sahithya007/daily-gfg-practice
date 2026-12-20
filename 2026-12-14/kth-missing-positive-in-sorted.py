# Kth Missing Positive in Sorted (Medium)
# https://www.geeksforgeeks.org/problems/kth-missing-positive-number-in-a-sorted-array/1

from bisect import bisect_left

class Solution:
    def kthMissing(self, arr, k):
        missing = [x - i - 1 for i, x in enumerate(arr)]
        return k + bisect_left(missing, k)
