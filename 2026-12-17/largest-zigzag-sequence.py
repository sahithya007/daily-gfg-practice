# Largest Zigzag Sequence (Easy)
# https://www.geeksforgeeks.org/problems/largest-zigzag-sequence5416/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def zigzagSequence(self, mat: list[list[int]]) -> int:
        n = len(mat)
        if n == 1:
            return mat[0][0]
        prev = mat[0][:]
        for r in range(1, n):
            order = sorted(range(n), key=lambda c: prev[c], reverse=True)
            best, second = order[0], order[1]
            cur = [0] * n
            for c in range(n):
                cur[c] = mat[r][c] + (prev[second] if c == best else prev[best])
            prev = cur
        return max(prev)
