# Level of Node (Medium)
# https://www.geeksforgeeks.org/problems/level-of-nodes-1587115620/1

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        from collections import deque
        if x == 0:
            return 0
        dist = [-1] * len(adj)
        dist[0] = 0
        q = deque([0])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    if v == x:
                        return dist[v]
                    q.append(v)
        return dist[x]
