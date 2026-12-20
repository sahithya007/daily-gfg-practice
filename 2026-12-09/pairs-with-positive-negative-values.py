# Pairs with Positive Negative values (Easy)
# https://www.geeksforgeeks.org/problems/pairs-with-positive-negative-values3719/1
# Solved 2026-12-09 — Python 3

from collections import Counter

class Solution:
    def posNegPair(self, arr):
        remaining = Counter(arr)
        ans = []
        for x in arr:
            if x != 0 and remaining[x] > 0 and remaining[-x] > 0:
                ans.append(x)
                ans.append(-x)
                remaining[x] -= 1
                remaining[-x] -= 1
        return ans
