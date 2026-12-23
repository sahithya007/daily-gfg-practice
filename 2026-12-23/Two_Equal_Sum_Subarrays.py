# Two Equal Sum Subarrays (Easy)
# https://www.geeksforgeeks.org/problems/split-an-array-into-two-equal-sum-subarrays/1
class Solution:
    def canSplit(self, arr):
        total = sum(arr)
        if total % 2:
            return False
        prefix = 0
        for value in arr[:-1]:
            prefix += value
            if prefix * 2 == total:
                return True
        return False
