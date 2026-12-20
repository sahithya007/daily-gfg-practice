# Two Repeated Elements
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/two-repeated-elements-1587115621/1
# Solved: 2026-11-19 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def twoRepeated(self, arr):
        seen = set()
        ans = []
        for x in arr:
            if x in seen:
                ans.append(x)
            else:
                seen.add(x)
        return ans
