# Check for Path in a 2D Grid with Obstacles (Medium)
# https://www.geeksforgeeks.org/problems/find-whether-path-exist5238/1
# Solved 2026-12-02 — Python 3

class Solution:
    def isPathPossible(self, mat):
        n = len(mat)
        src = next((i, j) for i in range(n) for j in range(n) if mat[i][j] == 1)
        stack = [src]
        seen = {src}
        while True:
            if not stack:
                return False
            i, j = stack.pop()
            if mat[i][j] == 2:
                return True
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = i + di, j + dj
                if 0 <= x < n and 0 <= y < n and mat[x][y] != 0 and (x, y) not in seen:
                    seen.add((x, y))
                    stack.append((x, y))
