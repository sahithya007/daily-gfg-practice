# Consecutive 1's not allowed
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/consecutive-1s-not-allowed1912/1
# Solved: 2026-11-19 | Status: Accepted, 44/44 tests | Language: Python 3

class Solution:
    def countStrings(self, n):
        # Count = Fib(n + 2): f(1) = 2, f(2) = 3, f(3) = 5, ...
        a, b = 1, 2
        for _ in range(n - 1):
            a, b = b, a + b
        return b
