# 1s Surrounded by 0s (Medium)
# https://www.geeksforgeeks.org/problems/1s-surrounded-by-0s/1
# Solved 2026-12-03 — Python 3

class Solution:
    def cntOnes(self, grid):
        from collections import deque
        n = len(grid)
        if n == 0:
            return 0
        m = len(grid[0])
        vis = [[False] * m for _ in range(n)]
        q = deque()
        for i in range(n):
            for j in range(m):
                if (i == 0 or i == n - 1 or j == 0 or j == m - 1) and grid[i][j] == 1:
                    vis[i][j] = True
                    q.append((i, j))
        while q:
            x, y = q.popleft()
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and not vis[nx][ny] and grid[nx][ny] == 1:
                    vis[nx][ny] = True
                    q.append((nx, ny))
        cnt = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and not vis[i][j]:
                    cnt += 1
        return cnt
