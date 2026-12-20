# Shortest Path in Undirected Graph — Medium
# https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1
# Accepted 2026-11-25 (211/211 tests), Python 3
import heapq

class Solution:
    def shortestPath(self, V, edges, src, dest):
        adj = [[] for _ in range(V + 1)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))
        best = {src: (0, (src,))}
        heap = [(0, (src,), src)]
        while heap:
            d, path, u = heapq.heappop(heap)
            if best.get(u) != (d, path):
                continue
            if u == dest:
                return list(path)
            for v, w in adj[u]:
                nd = d + w
                npath = path + (v,)
                if v not in best or nd < best[v][0] or (nd == best[v][0] and npath < best[v][1]):
                    best[v] = (nd, npath)
                    heapq.heappush(heap, (nd, npath, v))
        return [-1]
