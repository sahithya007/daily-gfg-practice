# Replace O's with X's
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/replace-os-with-xs0052/1
# Topic: Recursion, Matrix, Graph, BFS
# Tests passed: 1120/1120

class Solution:
    def fill(self, grid):
        if not grid or not grid[0]:
            return
        n = len(grid)
        m = len(grid[0])
        stack = []
        for j in range(m):
            if grid[0][j] == 'O':
                stack.append((0, j))
            if grid[n - 1][j] == 'O':
                stack.append((n - 1, j))
        for i in range(n):
            if grid[i][0] == 'O':
                stack.append((i, 0))
            if grid[i][m - 1] == 'O':
                stack.append((i, m - 1))
        while stack:
            i, j = stack.pop()
            if grid[i][j] != 'O':
                continue
            grid[i][j] = '#'
            if i > 0:
                stack.append((i - 1, j))
            if i + 1 < n:
                stack.append((i + 1, j))
            if j > 0:
                stack.append((i, j - 1))
            if j + 1 < m:
                stack.append((i, j + 1))
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 'O':
                    grid[i][j] = 'X'
                elif grid[i][j] == '#':
                    grid[i][j] = 'O'
