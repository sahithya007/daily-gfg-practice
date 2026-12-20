# Bridge Edge in Graph (Medium)
# https://www.geeksforgeeks.org/problems/bridge-edge-in-graph/1
# Solved 2026-12-08 — Python 3

class Solution:
    def isBridge(self, V: int, edges: list[list[int]], c: int, d: int) -> bool:
        # Build adjacency list, skipping one occurrence of edge (c, d)
        adj = [[] for _ in range(V)]
        skipped = False
        for u, v in edges:
            if not skipped and ((u == c and v == d) or (u == d and v == c)):
                skipped = True
                continue
            adj[u].append(v)
            adj[v].append(u)
        if not skipped:
            return False
        # Iterative DFS from c: if d is still reachable, (c, d) is not a bridge
        visited = [False] * V
        stack = [c]
        visited[c] = True
        while stack:
            node = stack.pop()
            if node == d:
                return False
            for nb in adj[node]:
                if not visited[nb]:
                    visited[nb] = True
                    stack.append(nb)
        return True
