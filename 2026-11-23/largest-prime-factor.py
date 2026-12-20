# Largest Prime Factor
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/largest-prime-factor2601/1
# Solved: 2026-11-23 (accepted, 1111/1111 test cases)

class Solution:
    def largestPrimeFactor(self, n):
        largest = 1
        d = 2
        while d * d <= n:
            if n % d == 0:
                largest = d
                while n % d == 0:
                    n //= d
            d += 1 if d == 2 else 2
        if n > 1:
            largest = max(largest, n)
        return largest
