# Ways to Climb Stairs Without Considering Order (Medium)
# https://www.geeksforgeeks.org/problems/count-ways-to-nth-stairorder-does-not-matter5639/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def nthStair(self, n):
        return n // 2 + 1
