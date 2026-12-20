# Raise to Power of Its Own Reverse
# Difficulty: Medium | Topic: Mathematical
# GFG: https://www.geeksforgeeks.org/problems/power-of-numbers-1587115620/1
# Solved: 2026-11-13 | Status: Accepted, 10/10 tests | Language: Python 3

class Solution:
    def reverseExponentiation(self, n):
        rev = int(str(n)[::-1])
        return pow(n, rev)
