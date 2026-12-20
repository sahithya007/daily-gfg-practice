# Two odd Occuring (Medium)
# https://www.geeksforgeeks.org/problems/two-numbers-with-odd-occurrences5846/1
# Solved 2026-12-05 — Python 3

class Solution:
    def twoOddNum(self, arr):
        xor_all = 0
        for x in arr:
            xor_all ^= x
        rightmost = xor_all & -xor_all
        a = 0
        b = 0
        for x in arr:
            if x & rightmost:
                a ^= x
            else:
                b ^= x
        return sorted([a, b], reverse=True)
