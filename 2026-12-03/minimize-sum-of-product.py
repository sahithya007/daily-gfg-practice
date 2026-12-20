# Minimize Sum of Product (Easy)
# https://www.geeksforgeeks.org/problems/minimize-the-sum-of-product1525/1
# Solved 2026-12-03 — Python 3

class Solution:
    def minProductSum(self, a, b):
        a.sort()
        b.sort(reverse=True)
        return sum(x * y for x, y in zip(a, b))
