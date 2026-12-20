# Min Steps by Knight
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/steps-by-knight5927/1
# Solved: 2026-11-19 | Status: Accepted, 150/150 tests | Language: Python 3

class Solution:
    def minStepToReachTarget(self, knightPos: list[int], targetPos: list[int], n: int) -> int:
        sx, sy = knightPos[0] - 1, knightPos[1] - 1
        tx, ty = targetPos[0] - 1, targetPos[1] - 1
        if sx == tx and sy == ty:
            return 0
        moves = ((2, 1), (2, -1), (-2, 1), (-2, -1),
                 (1, 2), (1, -2), (-1, 2), (-1, -2))
        visited = bytearray(n * n)
        visited[sx * n + sy] = 1
        q = [(sx, sy, 0)]
        head = 0
        while head < len(q):
            x, y, d = q[head]
            head += 1
            nd = d + 1
            for dx, dy in moves:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < n and not visited[nx * n + ny]:
                    if nx == tx and ny == ty:
                        return nd
                    visited[nx * n + ny] = 1
                    q.append((nx, ny, nd))
        return -1
