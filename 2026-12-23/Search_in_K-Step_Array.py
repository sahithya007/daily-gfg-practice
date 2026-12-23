# Search in K-Step Array (Easy)
# https://www.geeksforgeeks.org/problems/searching-in-an-array-where-adjacent-differ-by-at-most-k0456/1
class Solution:
    def findStepKeyIndex(self, arr, k, x):
        i = 0
        while i < len(arr):
            if arr[i] == x:
                return i
            step = max(1, abs(arr[i] - x) // k) if k else 1
            i += step
        return -1
