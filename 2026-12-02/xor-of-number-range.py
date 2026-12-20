# XOR of Number Range (Easy)
# https://www.geeksforgeeks.org/problems/find-xor-of-numbers-from-l-to-r/1
# Solved 2026-12-02 — Python 3

class Solution:
    def findXOR(self, l: int, r: int) -> int:
        def xor_upto(n):
            if n < 0:
                return 0
            m = n % 4
            if m == 0:
                return n
            if m == 1:
                return 1
            if m == 2:
                return n + 1
            return 0
        return xor_upto(r) ^ xor_upto(l - 1)
