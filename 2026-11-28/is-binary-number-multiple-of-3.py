# Is Binary Number Multiple of 3 (Easy)
# https://www.geeksforgeeks.org/problems/is-binary-number-multiple-of-30654/1
# Solved 2026-11-28 — Python 3

class Solution:
    def isMultipleOf3(self, s):
        rem = 0
        for ch in s:
            rem = (rem * 2 + (1 if ch == '1' else 0)) % 3
        return rem == 0
