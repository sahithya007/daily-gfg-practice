# Max Subarray Sum for Values Limited by k (Easy)
# https://www.geeksforgeeks.org/problems/you-and-your-books/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def maxSum(self, arr, k):
        best = 0
        current = 0
        for x in arr:
            if x <= k:
                current += x
                best = max(best, current)
            else:
                current = 0
        return best
