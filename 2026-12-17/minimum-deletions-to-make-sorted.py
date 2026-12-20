# Minimum Deletions to Make Sorted (Easy)
# https://www.geeksforgeeks.org/problems/minimum-number-of-deletions-to-make-a-sorted-sequence3248/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def minDeletions(self, arr):
        from bisect import bisect_left
        tails = []
        for x in arr:
            i = bisect_left(tails, x)
            if i == len(tails):
                tails.append(x)
            else:
                tails[i] = x
        return len(arr) - len(tails)
