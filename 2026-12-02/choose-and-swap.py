# Choose and Swap (Easy)
# https://www.geeksforgeeks.org/problems/choose-and-swap0531/1
# Solved 2026-12-02 — Python 3

class Solution:
    def chooseSwap(self, s):
        first = {}
        for i, ch in enumerate(s):
            first.setdefault(ch, i)
        for i in range(len(s) + 1):
            if i == len(s):
                return s
            cands = [c for c in first if c < s[i] and first[c] > i]
            if cands:
                c = min(cands)
                return s.translate(str.maketrans({s[i]: c, c: s[i]}))
