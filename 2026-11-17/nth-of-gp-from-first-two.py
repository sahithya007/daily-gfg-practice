# Nth of GP from First Two
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/gp-term/1
# Solved: 2026-11-17 | Status: Accepted, 100/100 tests | Language: Python 3

from fractions import Fraction

class Solution:
    def termOfGP(self, a, b, n):
        if n == 1:
            return a
        if a == 0:
            return 0
        # Exact rational arithmetic: a * (b/a)^(n-1), truncated to int
        # (the problem expects an integer term).
        term = Fraction(a) * Fraction(b, a) ** (n - 1)
        return int(term)
