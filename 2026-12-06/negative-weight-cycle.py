# Negative Weight Cycle (Medium)
# https://www.geeksforgeeks.org/problems/negative-weight-cycle3504/1
# Solved 2026-12-06 — Python 3

class Solution:
    def isNegativeWeightCycle(self, V: int, edges: list[list[int]]) -> bool:
        dist = [0] * V
        for _ in range(V):
            updated = False
            for u, v, w in edges:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    updated = True
            if not updated:
                return False
        return True
