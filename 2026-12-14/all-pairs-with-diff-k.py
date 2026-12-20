# All Pairs with Diff k (Easy)
# https://www.geeksforgeeks.org/problems/pairs-with-difference-k1713/1

from collections import Counter

class Solution:
    def countPairs(self, arr, k):
        freq = Counter(arr)
        return sum(c * (c - 1) // 2 for c in freq.values()) if k == 0 else sum(freq[x] * freq[x + k] for x in freq)
