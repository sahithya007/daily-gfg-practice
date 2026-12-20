# Max Sum Pairing with Diff Less than K (Easy)
# https://www.geeksforgeeks.org/problems/pairs-with-specific-difference1533/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def sumDiffPairs(self, arr, k):
        arr.sort(reverse=True)
        total = 0
        i = 0
        while i < len(arr) - 1:
            if arr[i] - arr[i + 1] < k:
                total += arr[i] + arr[i + 1]
                i += 2
            else:
                i += 1
        return total
