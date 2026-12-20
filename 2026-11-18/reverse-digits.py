# Reverse Digits
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/reverse-digit0316/1
# Solved: 2026-11-18 | Status: Accepted, 100/100 tests | Language: Python 3

class Solution:
    def reverseDigits(self, n):
        rev = 0
        while n > 0:
            rev = rev * 10 + n % 10
            n //= 10
        return rev
