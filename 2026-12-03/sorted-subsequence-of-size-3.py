# Sorted Subsequence of Size 3 (Easy)
# https://www.geeksforgeeks.org/problems/sorted-subsequence-of-size-3/1
# Solved 2026-12-03 — Python 3

class Solution:
    def find3Numbers(self, arr):
        n = len(arr)
        if n < 3:
            return []
        smaller = [-1] * n
        mn = arr[0]
        for i in range(1, n):
            if arr[i] > mn:
                smaller[i] = mn
            else:
                mn = arr[i]
        greater = [-1] * n
        mx = arr[-1]
        for i in range(n - 2, -1, -1):
            if arr[i] < mx:
                greater[i] = mx
            else:
                mx = arr[i]
        for i in range(n):
            if smaller[i] != -1 and greater[i] != -1:
                return [smaller[i], arr[i], greater[i]]
        return []
