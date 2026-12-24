# K-th Missing in Sorted (Easy)
# https://www.geeksforgeeks.org/problems/k-th-missing-element3635/1
class Solution:
    def KthMissingElement(self, arr, k):
        for i in range(len(arr) - 1):
            gap = arr[i + 1] - arr[i] - 1
            if k <= gap:
                return arr[i] + k
            k -= gap
        return -1
