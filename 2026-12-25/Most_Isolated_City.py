# Most Isolated City (Medium)
# https://www.geeksforgeeks.org/problems/city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/1
class Solution:
    def findCity(self, n: int, edges: list[list[int]], dis: int) -> int:
        INF = 10**18
        dist = [[INF] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
        for u, v, w in edges:
            dist[u][v] = min(dist[u][v], w)
            dist[v][u] = min(dist[v][u], w)
        for k in range(n):
            dk = dist[k]
            for i in range(n):
                dik = dist[i][k]
                if dik == INF:
                    continue
                di = dist[i]
                for j in range(n):
                    if di[j] > dik + dk[j]:
                        di[j] = dik + dk[j]
        ans = -1
        best = n + 1
        for i in range(n):
            cnt = sum(1 for j in range(n) if j != i and dist[i][j] <= dis)
            if cnt <= best:
                best = cnt
                ans = i
        return ans
