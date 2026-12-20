# First Repeated Character (Easy)
# https://www.geeksforgeeks.org/problems/find-first-repeated-character4108/1
# Solved 2026-12-01 — Python 3

class Solution:
    def firstRepChar(self, s):
        seen = set()
        for ch in s:
            if ch in seen:
                return ch
            seen.add(ch)
        return "-1"
