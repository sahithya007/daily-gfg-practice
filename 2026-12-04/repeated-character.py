# Repeated Character (Easy)
# https://www.geeksforgeeks.org/problems/repeated-character2058/1
# Solved 2026-12-04 — Python 3

class Solution:
    def firstRep(self, s: str) -> str:
        from collections import Counter
        freq = Counter(s)
        for ch in s:
            if freq[ch] > 1:
                return ch
        return '#'
