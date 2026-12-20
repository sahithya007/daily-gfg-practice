# Floyd Warshall
# Difficulty: Medium | Topic: Graph
# GFG: https://www.geeksforgeeks.org/problems/implementing-floyd-warshall2042/1
# Solved: 2026-11-13 | Status: Accepted, 1120/1120 tests | Language: Python 3

class Solution:
    def floydWarshall(self, dist):
        n = len(dist)
        INF = 10 ** 8
        for k in range(n):
            for i in range(n):
                if dist[i][k] == INF:
                    continue
                for j in range(n):
                    if dist[k][j] == INF:
                        continue
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
        return dist
