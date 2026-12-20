# Mother Vertex (Medium)
# https://www.geeksforgeeks.org/problems/mother-vertex/1
# Solved 2026-12-03 — Python 3

class Solution:
    def findMotherVertex(self, adj):
        n = len(adj)
        if n == 0:
            return -1
        vis = [False] * n
        order = []
        for s in range(n):
            if vis[s]:
                continue
            stack = [(s, 0)]
            vis[s] = True
            while stack:
                u, idx = stack[-1]
                if idx < len(adj[u]):
                    v = adj[u][idx]
                    stack[-1] = (u, idx + 1)
                    if not vis[v]:
                        vis[v] = True
                        stack.append((v, 0))
                else:
                    order.append(u)
                    stack.pop()
        cand = order[-1]
        vis2 = [False] * n
        stack = [cand]
        vis2[cand] = True
        cnt = 0
        while stack:
            u = stack.pop()
            cnt += 1
            for v in adj[u]:
                if not vis2[v]:
                    vis2[v] = True
                    stack.append(v)
        if cnt != n:
            return -1
        radj = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                radj[v].append(u)
        vis3 = [False] * n
        stack = [cand]
        vis3[cand] = True
        comp = []
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in radj[u]:
                if not vis3[v] and vis2[v]:
                    vis3[v] = True
                    stack.append(v)
        return min(comp)
