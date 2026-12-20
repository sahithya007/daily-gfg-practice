# Distance of Nearest 1 in Grid — Medium
# https://www.geeksforgeeks.org/problems/distance-of-nearest-cell-having-1-1587115620/1
# Accepted 2026-11-24 (1112/1112 tests), Python 3
from collections import deque

class Solution:
    def nearest(self, grid):
        # code here
        n = len(grid)
        m = len(grid[0])
        dist = [[-1] * m for _ in range(n)]
        q = deque()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    dist[i][j] = 0
                    q.append((i, j))
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while q:
            x, y = q.popleft()
            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
        return dist
