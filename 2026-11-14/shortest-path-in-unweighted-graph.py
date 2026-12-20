# Shortest Path in Unweighted Graph
# Difficulty: Medium | Topic: Graph / BFS
# GFG: https://www.geeksforgeeks.org/problems/shortest-path-in-undirected-graph-having-unit-distance/1
# Solved: 2026-11-14 | Status: Accepted, 1112/1112 tests | Language: Python 3

from collections import deque

class Solution:
    def shortestPath(self, adj: list[list[int]], src: int, dest: int) -> int:
        if src == dest:
            return 0
        if dest < 0 or dest >= len(adj) or src < 0 or src >= len(adj):
            return -1
        dist = [-1] * len(adj)
        dist[src] = 0
        q = deque([src])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if 0 <= v < len(adj) and dist[v] == -1:
                    dist[v] = dist[u] + 1
                    if v == dest:
                        return dist[v]
                    q.append(v)
        return -1
