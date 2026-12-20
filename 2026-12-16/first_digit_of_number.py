# First Digit of Number (Easy)
# https://www.geeksforgeeks.org/problems/first-digit-of-a-number/1

class Solution:
    def firstDigit(self, n: int) -> int:
        while n >= 10:
            n //= 10
        return n
