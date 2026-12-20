# Count Islands After Every Operation (Medium)
# https://www.geeksforgeeks.org/problems/number-of-islands/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def numOfIslands(self, n: int, m: int, operators) -> list:
        parent = list(range(n * m))
        land = [[False] * m for _ in range(n)]
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        ans = []
        count = 0
        for r, c in operators:
            if not land[r][c]:
                land[r][c] = True
                count += 1
                for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m and land[nr][nc]:
                        a, b = find(r * m + c), find(nr * m + nc)
                        if a != b:
                            parent[a] = b
                            count -= 1
            ans.append(count)
        return ans
