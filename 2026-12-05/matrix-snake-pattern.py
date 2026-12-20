# Matrix Snake Pattern (Easy)
# https://www.geeksforgeeks.org/problems/print-matrix-in-snake-pattern-1587115621/1
# Solved 2026-12-05 — Python 3

class Solution:
    def snakePattern(self, matrix):
        res = []
        for i, row in enumerate(matrix):
            if i % 2 == 0:
                res.extend(row)
            else:
                res.extend(reversed(row))
        return res
