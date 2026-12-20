# Modular Inverse (Easy)
# https://www.geeksforgeeks.org/problems/modular-multiplicative-inverse-1587115620/1
# Solved 2026-12-04 — Python 3

class Solution:
    def modInverse(self, n, m):
        def egcd(a, b):
            if b == 0:
                return (a, 1, 0)
            g, x1, y1 = egcd(b, a % b)
            return (g, y1, x1 - (a // b) * y1)
        g, x, _ = egcd(n, m)
        if g != 1:
            return -1
        return x % m
