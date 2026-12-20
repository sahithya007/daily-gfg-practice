# Replace Elements by Ranks — Easy
# https://www.geeksforgeeks.org/problems/convert-an-array-to-reduced-form1101/1
# Accepted 2026-11-26 (1014/1014 tests), Python 3
class Solution:
    def replaceWithRank(self, arr):
        indexed = sorted(range(len(arr)), key=lambda i: arr[i])
        for rank, idx in enumerate(indexed):
            arr[idx] = rank
