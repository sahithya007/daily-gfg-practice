# Minimum Deletions for Palindrome (Medium)
# https://www.geeksforgeeks.org/problems/minimum-deletions1648/1
# Solved 2026-12-02 — Python 3

from functools import lru_cache
class Solution:
    def minDeletions(self, s):
        @lru_cache(None)
        def f(i, j):
            return 0 if i >= j else (f(i + 1, j - 1) if s[i] == s[j] else 1 + min(f(i + 1, j), f(i, j - 1)))
        return f(0, len(s) - 1)
