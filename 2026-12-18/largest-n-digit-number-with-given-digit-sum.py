# Largest n Digit Number with Given Digit Sum (Easy)
# https://www.geeksforgeeks.org/problems/largest-number-with-given-sum-1587115620/1
class Solution:
    def largestNumber(self, n, s):
        if s > 9 * n:
            return "-1"
        digits = []
        remaining = s
        for _ in range(n):
            digit = min(9, remaining)
            digits.append(str(digit))
            remaining -= digit
        return "".join(digits)
