# Swap Pairs Make Sum Equal
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/swapping-pairs-make-sum-equal4142/1
# Tests passed: 1111/1111

class Solution:
    def findSwapValues(self, a, b):
        sumA = sum(a)
        sumB = sum(b)
        diff = sumB - sumA
        if diff % 2 != 0:
            return False
        need = diff // 2
        setB = set(b)
        for x in a:
            if x + need in setB:
                return True
        return False
