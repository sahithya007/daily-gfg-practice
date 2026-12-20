# M-Coloring Problem
# Difficulty: Medium | Topic: Graph / Backtracking
# GFG: https://www.geeksforgeeks.org/problems/m-coloring-problem-1587115620/1
# Solved: 2026-11-14 | Status: Accepted, 361/361 tests | Language: Python 3

class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        if n == 0:
            return True
        for v in range(n):
            if v in adj[v]:
                return False
        if m >= n:
            return True
        order = sorted(range(n), key=lambda x: -len(adj[x]))
        color = [0] * n
        def dfs(idx):
            if idx == n:
                return True
            v = order[idx]
            used = set()
            for u in adj[v]:
                if color[u]:
                    used.add(color[u])
            for c in range(1, m + 1):
                if c not in used:
                    color[v] = c
                    if dfs(idx + 1):
                        return True
                    color[v] = 0
            return False
        return dfs(0)
