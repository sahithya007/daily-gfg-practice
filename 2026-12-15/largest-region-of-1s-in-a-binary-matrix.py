# Largest Region of 1's in a Binary Matrix (Medium)
# https://www.geeksforgeeks.org/problems/length-of-largest-region-of-1s-1587115620/1

class Solution:
    def largestRegion(self, grid):
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        seen = [[False] * cols for _ in range(rows)]
        best = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and not seen[r][c]:
                    stack = [(r, c)]
                    seen[r][c] = True
                    count = 0
                    while stack:
                        x, y = stack.pop()
                        count += 1
                        for dx in (-1, 0, 1):
                            for dy in (-1, 0, 1):
                                nx, ny = x + dx, y + dy
                                if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 1 and not seen[nx][ny]:
                                    seen[nx][ny] = True
                                    stack.append((nx, ny))
                    best = max(best, count)
        return best
