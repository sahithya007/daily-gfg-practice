# Trailing Zeroes in Factorial
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/trailing-zeroes-in-factorial5134/1
# Solved: 2026-11-23 (accepted, 1111/1111 test cases)

class Solution:
    def trailingZeroes(self,n):
        count = 0
        while n:
            n //= 5
            count += n
        return count
