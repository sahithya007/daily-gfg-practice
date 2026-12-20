# Not a Subset Sum (Medium)
# https://www.geeksforgeeks.org/problems/smallest-number-subset1220/1
# Solved 2026-12-04 — Python 3

class Solution:
    def findSmallest(self, arr):
        arr.sort()
        res = 1
        for x in arr:
            if x > res:
                break
            res += x
        return res
