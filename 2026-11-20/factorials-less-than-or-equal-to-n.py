# Factorials Less than or Equal to n
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/find-all-factorial-numbers-less-than-or-equal-to-n3548/1
# Topic: Mathematics
# Tests passed: 159/159

class Solution:
    def factorialNumbers(self, n):
        res = []
        fact = 1
        i = 1
        while fact <= n:
            res.append(fact)
            i += 1
            fact *= i
        return res
