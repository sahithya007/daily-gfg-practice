# Median in Stream
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/find-median-in-a-stream-1587115620/1
# Solved: 2026-11-17 | Status: Accepted, 1111/1111 tests | Language: Python 3

import heapq

class Solution:
    def getMedian(self, arr):
        low = []   # max-heap (negated) for the lower half
        high = []  # min-heap for the upper half
        result = []
        for x in arr:
            heapq.heappush(low, -x)
            heapq.heappush(high, -heapq.heappop(low))
            if len(high) > len(low):
                heapq.heappush(low, -heapq.heappop(high))
            if len(low) > len(high):
                result.append(float(-low[0]))
            else:
                result.append((-low[0] + high[0]) / 2.0)
        return result
