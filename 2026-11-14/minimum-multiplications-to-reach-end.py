# Minimum Multiplications to Reach End
# Difficulty: Medium | Topic: Graph / BFS
# GFG: https://www.geeksforgeeks.org/problems/minimum-multiplications-to-reach-end/1
# Solved: 2026-11-14 | Status: Accepted, 1115/1115 tests | Language: Python 3

from collections import deque

class Solution:
    def minSteps(self, arr, start, end):
        if start == end:
            return 0
        dist = [-1] * 1000
        dist[start] = 0
        q = deque([start])
        while q:
            u = q.popleft()
            for a in arr:
                v = (u * a) % 1000
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    if v == end:
                        return dist[v]
                    q.append(v)
        return -1
