# Euler Circuit and Path (Medium)
# https://www.geeksforgeeks.org/problems/euler-circuit-and-path/1
# Solved 2026-11-28 — Python 3

class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)
        deg = [len(adj[i]) for i in range(n)]
        start = -1
        for i in range(n):
            if deg[i] > 0:
                start = i
                break
        if start == -1:
            return 2
        visited = [False] * n
        stack = [start]
        visited[start] = True
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    stack.append(v)
        for i in range(n):
            if deg[i] > 0 and not visited[i]:
                return 0
        odd = sum(1 for d in deg if d % 2 == 1)
        if odd == 0:
            return 2
        if odd == 2:
            return 1
        return 0
