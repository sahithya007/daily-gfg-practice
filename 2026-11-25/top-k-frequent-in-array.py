# Top K Frequent in Array — Medium
# https://www.geeksforgeeks.org/problems/top-k-frequent-elements-in-array/1
# Accepted 2026-11-25 (1122/1122 tests), Python 3
from collections import Counter

class Solution:
    def topKFreq(self, arr, k):
        freq = Counter(arr)
        return sorted(freq, key=lambda x: (-freq[x], -x))[:k]
