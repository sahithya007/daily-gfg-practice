# Snake and Ladder Problem (Medium)
# https://www.geeksforgeeks.org/problems/snake-and-ladder-problem4816/1
from collections import deque

class Solution:
    def minThrows(self, n, lad, sn):
        target = n * n
        if target == 1:
            return 0
        jump = {}
        for i in range(0, len(lad) - 1, 2):
            jump[lad[i]] = lad[i + 1]
        for i in range(0, len(sn) - 1, 2):
            jump[sn[i]] = sn[i + 1]
        dist = {1: 0}
        q = deque([1])
        while q:
            cur = q.popleft()
            for dice in range(1, 7):
                nxt = cur + dice
                if nxt > target:
                    continue
                nxt = jump.get(nxt, nxt)
                if nxt == target:
                    return dist[cur] + 1
                if nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)
        return -1
