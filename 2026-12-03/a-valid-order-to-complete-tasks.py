# A Valid Order to Complete Tasks (Medium)
# https://www.geeksforgeeks.org/problems/course-schedule/1
# Solved 2026-12-03 — Python 3

class Solution:
    def findOrder(self, n, pre):
        from collections import deque
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        for x, y in pre:
            adj[y].append(x)
            indeg[x] += 1
        q = deque([i for i in range(n) if indeg[i] == 0])
        ans = []
        while q:
            u = q.popleft()
            ans.append(u)
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return ans if len(ans) == n else []
