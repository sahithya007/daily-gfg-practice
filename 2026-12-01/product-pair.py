# Product Pair (Easy)
# https://www.geeksforgeeks.org/problems/equal-to-product3836/1
# Solved 2026-12-01 — Python 3

class Solution:
    def isProduct(self, arr, target):
        seen = set()
        for x in arr:
            if x == 0:
                if target == 0 and seen:
                    return True
            elif target % x == 0 and (target // x) in seen:
                return True
            seen.add(x)
        return False
