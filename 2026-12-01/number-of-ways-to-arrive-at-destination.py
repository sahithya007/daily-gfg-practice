# Number of Ways to Arrive at Destination (Medium)
# https://www.geeksforgeeks.org/problems/number-of-ways-to-arrive-at-destination/1
# Solved 2026-12-01 — Python 3

import heapq
class Solution:
    def countPaths(self, V: int, edges: list[list[int]]) -> int:
        MOD = 10 ** 9 + 7
        adj = [[] for _ in range(V)]
        for u, v, t in edges:
            adj[u].append((v, t))
            adj[v].append((u, t))
        INF = float('inf')
        dist = [INF] * V
        ways = [0] * V
        dist[0] = 0
        ways[0] = 1
        pq = [(0, 0)]
        while pq:
            d, u = heapq.heappop(pq)
            if d != dist[u]:
                continue
            for v, t in adj[u]:
                nd = d + t
                if nd < dist[v]:
                    dist[v] = nd
                    ways[v] = ways[u]
                    heapq.heappush(pq, (nd, v))
                elif nd == dist[v]:
                    ways[v] = (ways[v] + ways[u]) % MOD
        return ways[V - 1] % MOD
