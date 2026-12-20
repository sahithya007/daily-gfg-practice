# Kth Largest in Stream (Medium)
# https://www.geeksforgeeks.org/problems/kth-largest-element-in-a-stream2220/1
# Solved 2026-11-30 — Python 3

class Solution:
    def kthLargest(self, arr, k):
        import heapq
        heap = []
        res = []
        for x in arr:
            heapq.heappush(heap, x)
            if len(heap) > k:
                heapq.heappop(heap)
            res.append(heap[0] if len(heap) == k else -1)
        return res
