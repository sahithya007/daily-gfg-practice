# Sum Of Digits
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/sum-of-digits1742/1
# Tests passed: 260/260

class Solution:
    def sumOfDigits(self, n):
        return sum(int(d) for d in str(n))
