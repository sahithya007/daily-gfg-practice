# Padovan Sequence (Easy)
# https://www.geeksforgeeks.org/problems/padovan-sequence2855/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def padovanSequence(self, n):
        MOD = 10 ** 9 + 7
        if n < 3:
            return 1
        a, b, c = 1, 1, 1
        for _ in range(3, n + 1):
            a, b, c = b, c, (a + b) % MOD
        return c
