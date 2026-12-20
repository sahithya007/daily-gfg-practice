# Arithmetic Number
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/arithmetic-number2815/1
# Solved: 2026-11-15 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def inSequence(self, a: int, b: int, c: int) -> int:
        if a == b:
            return 1
        if c == 0:
            return 0
        diff = b - a
        if (diff > 0 and c < 0) or (diff < 0 and c > 0):
            return 0
        return 1 if diff % c == 0 else 0
