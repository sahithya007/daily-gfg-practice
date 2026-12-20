# K Closest in Sorted Array (Medium)
# https://www.geeksforgeeks.org/problems/k-closest-elements3619/1
# Solved 2026-12-01 — Python 3

class Solution:
    def findKClosest(self, arr, k, x):
        cand = [a for a in arr if a != x]
        cand.sort(key=lambda a: (abs(a - x), -a))
        return cand[:k]
