# Fraction to Repeating Decimal (Medium)
# https://www.geeksforgeeks.org/problems/a-simple-fraction0921/1

class Solution:
    def calculateFraction(self, a, b):
        if a % b == 0:
            return str(a // b)
        ans = str(a // b) + '.'
        rem = a % b
        seen = {}
        digits = []
        while rem != 0 and rem not in seen:
            seen[rem] = len(digits)
            rem *= 10
            digits.append(str(rem // b))
            rem %= b
        if rem == 0:
            return ans + ''.join(digits)
        start = seen[rem]
        return ans + ''.join(digits[:start]) + '(' + ''.join(digits[start:]) + ')'
