# Count Paths from Top Left to Bottom Right
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/number-of-paths0926/1
# Solved: 2026-11-17 | Status: Accepted, 1216/1216 tests | Language: Python 3

import math

class Solution:
    def numberOfPaths(self, m, n):
        # Choose the positions of the (m-1) down moves among
        # the (m-1) + (n-1) total moves.
        return math.comb(m + n - 2, m - 1)
