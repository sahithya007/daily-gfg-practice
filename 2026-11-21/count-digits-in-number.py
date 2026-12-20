# Count Digits in Number
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/count-total-digits-in-a-number/1
# Topic: Recursion
# Tests passed: 1115/1115

class Solution:
    def countDigits(self, n: int) -> int:
        if n == 0:
            return 1
        count = 0
        n = abs(n)
        while n > 0:
            count += 1
            n //= 10
        return count
