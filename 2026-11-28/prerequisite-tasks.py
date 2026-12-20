# Prerequisite Tasks (Medium)
# https://www.geeksforgeeks.org/problems/prerequisite-tasks/1
# Solved 2026-11-28 — Python 3

class Solution:
    def prerequisiteTasks(self, n, pre):
        from collections import deque
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        for a, b in pre:
            adj[b].append(a)
            indeg[a] += 1
        q = deque([i for i in range(n) if indeg[i] == 0])
        cnt = 0
        while q:
            u = q.popleft()
            cnt += 1
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return cnt == n
