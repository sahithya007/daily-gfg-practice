# Two Unique Among Pairs
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/finding-the-numbers0215/1
# Solved: 2026-11-16 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def singleNum(self, arr):
        xor_all = 0
        for x in arr:
            xor_all ^= x
        bit = xor_all & -xor_all
        a = 0
        b = 0
        for x in arr:
            if x & bit:
                a ^= x
            else:
                b ^= x
        return sorted([a, b])
