# Safe States (Medium)
# https://www.geeksforgeeks.org/problems/eventual-safe-states/1
# Solved 2026-12-07 — Python 3

class Solution:
    def safeNodes(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        rev = [[] for _ in range(n)]
        outdeg = [0] * n
        for u in range(n):
            outdeg[u] = len(adj[u])
            for v in adj[u]:
                rev[v].append(u)
        from collections import deque
        q = deque([i for i in range(n) if outdeg[i] == 0])
        safe = [False] * n
        while q:
            u = q.popleft()
            safe[u] = True
            for p in rev[u]:
                outdeg[p] -= 1
                if outdeg[p] == 0:
                    q.append(p)
        return [i for i in range(n) if safe[i]]
