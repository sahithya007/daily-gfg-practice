# Game with String (Medium)
# https://www.geeksforgeeks.org/problems/game-with-string4100/1

import heapq
from collections import Counter

class Solution:
    def minValue(self, s: str, k: int) -> int:
        heap = [-c for c in Counter(s).values()]
        heapq.heapify(heap)
        for _ in range(k):
            top = -heapq.heappop(heap)
            if top > 1:
                heapq.heappush(heap, -(top - 1))
        return sum(x * x for x in heap)
