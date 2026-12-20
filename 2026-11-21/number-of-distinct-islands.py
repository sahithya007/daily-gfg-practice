# Number of Distinct Islands
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/number-of-distinct-islands/1
# Topics: DFS, Graph, BFS
# Tests passed: 183/183

class Solution:
    def countDistinctIslands(self, grid):
        if not grid:
            return 0
        n = len(grid)
        m = len(grid[0])
        seen = set()
        shapes = set()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 'L' and (i, j) not in seen:
                    stack = [(i, j)]
                    seen.add((i, j))
                    cells = []
                    while stack:
                        x, y = stack.pop()
                        cells.append((x - i, y - j))
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nx, ny = x + dx, y + dy
                            if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 'L' and (nx, ny) not in seen:
                                seen.add((nx, ny))
                                stack.append((nx, ny))
                    shapes.add(tuple(sorted(cells)))
        return len(shapes)
