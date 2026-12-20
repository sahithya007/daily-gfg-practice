# Mean And Median of Array (Easy)
# https://www.geeksforgeeks.org/problems/mean-and-median-1587115620/1
# Solved 2026-12-02 — Python 3

class Solution:
    def median(self, arr):
        s = sorted(arr)
        n = len(s)
        if n % 2 == 1:
            return s[n // 2]
        return (s[n // 2 - 1] + s[n // 2]) // 2
    def mean(self, arr):
        return sum(arr) // len(arr)
