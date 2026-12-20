# All Triplets with Zero Sum (Medium)
# https://www.geeksforgeeks.org/problems/find-all-triplets-with-zero-sum/1

from bisect import bisect_right
from collections import defaultdict

class Solution:
    def findTriplets(self, arr):
        positions = defaultdict(list)
        for index, value in enumerate(arr):
            positions[value].append(index)
        result = []
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                needed = -(arr[i] + arr[j])
                candidates = positions.get(needed, [])
                start = bisect_right(candidates, j)
                for k in candidates[start:]:
                    result.append([i, j, k])
        return result
