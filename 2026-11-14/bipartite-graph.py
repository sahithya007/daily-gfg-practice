# Bipartite Graph
# Difficulty: Medium | Topic: Graph / BFS colouring
# GFG: https://www.geeksforgeeks.org/problems/bipartite-graph/1
# Solved: 2026-11-14 | Status: Accepted, 221/221 tests | Language: Python 3

from collections import deque

class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        color = [-1] * n
        for s in range(n):
            if color[s] != -1:
                continue
            color[s] = 0
            q = deque([s])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if color[v] == -1:
                        color[v] = color[u] ^ 1
                        q.append(v)
                    elif color[v] == color[u]:
                        return False
        return True
