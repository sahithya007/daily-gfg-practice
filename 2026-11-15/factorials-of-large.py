# Factorials of Large
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/factorials-of-large-numbers2508/1
# Solved: 2026-11-15 | Status: Accepted, 1111/1111 tests | Language: Python 3

import math


class Solution:
    def factorial(self, n):
        return [int(d) for d in str(math.factorial(n))]
