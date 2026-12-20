# Minimum Sum of Absolute Differences of Pairs (Easy)
# https://www.geeksforgeeks.org/problems/minimum-sum-of-absolute-differences-of-pairs/1
class Solution:
    def findMinSum(self, a, b):
        a.sort()
        b.sort()
        return sum(abs(x - y) for x, y in zip(a, b))
