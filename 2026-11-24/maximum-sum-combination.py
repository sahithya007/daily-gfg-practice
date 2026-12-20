# Maximum Sum Combination — Medium
# https://www.geeksforgeeks.org/problems/maximum-sum-combination/1
# Accepted 2026-11-24 (1111/1111 tests), Python 3
import heapq

class Solution:
    def topKSumPairs(self, a, b, k):
        # code here
        a.sort(reverse=True)
        b.sort(reverse=True)
        n = len(a)
        heap = [(-(a[0] + b[0]), 0, 0)]
        seen = {(0, 0)}
        res = []
        while heap and len(res) < k:
            neg, i, j = heapq.heappop(heap)
            res.append(-neg)
            if i + 1 < n and (i + 1, j) not in seen:
                seen.add((i + 1, j))
                heapq.heappush(heap, (-(a[i + 1] + b[j]), i + 1, j))
            if j + 1 < n and (i, j + 1) not in seen:
                seen.add((i, j + 1))
                heapq.heappush(heap, (-(a[i] + b[j + 1]), i, j + 1))
        return res
