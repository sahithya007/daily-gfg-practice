# Intersection of Two Sorted Arrays — Easy
# https://www.geeksforgeeks.org/problems/intersection-of-two-sorted-array-1587115620/1
# Accepted 2026-11-26 (1115/1115 tests), Python 3
class Solution:
    def intersection(self, arr1, arr2):
        i = j = 0
        res = []
        while i < len(arr1) and j < len(arr2):
            if arr1[i] == arr2[j]:
                if not res or res[-1] != arr1[i]:
                    res.append(arr1[i])
                i += 1
                j += 1
            elif arr1[i] < arr2[j]:
                i += 1
            else:
                j += 1
        return res
