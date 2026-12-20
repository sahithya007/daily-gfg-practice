# Nth Number Without 9 (Medium)
# https://www.geeksforgeeks.org/problems/nth-natural-number/1
# Solved 2026-12-09 — Python 3

class Solution:
    def findNth(self, n: str) -> str:
        x = int(n)
        if x == 0:
            return "0"
        digits = []
        while x > 0:
            digits.append(str(x % 9))
            x //= 9
        return ''.join(reversed(digits))
