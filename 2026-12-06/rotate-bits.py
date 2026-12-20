# Rotate Bits (Easy)
# https://www.geeksforgeeks.org/problems/rotate-bits4524/1
# Solved 2026-12-06 — Python 3

class Solution:
    def rotate(self, n: int, d: int) -> list[int]:
        d = d % 16
        if d == 0:
            return [n, n]
        left = ((n << d) | (n >> (16 - d))) & 0xFFFF
        right = ((n >> d) | (n << (16 - d))) & 0xFFFF
        return [left, right]
