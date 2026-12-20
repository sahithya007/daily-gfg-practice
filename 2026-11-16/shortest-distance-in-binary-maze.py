# Shortest Distance in Binary Maze
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/shortest-path-in-a-binary-maze-1655453161/1
# Solved: 2026-11-16 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def shortestPath(self, mat: list[list[int]], src: list[int], dest: list[int]) -> int:
        from collections import deque
        n, m = len(mat), len(mat[0])
        if mat[src[0]][src[1]] == 0 or mat[dest[0]][dest[1]] == 0:
            return -1
        if src == dest:
            return 0
        dist = [[-1] * m for _ in range(n)]
        q = deque()
        q.append((src[0], src[1]))
        dist[src[0]][src[1]] = 0
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and mat[nx][ny] == 1 and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    if [nx, ny] == dest:
                        return dist[nx][ny]
                    q.append((nx, ny))
        return -1
