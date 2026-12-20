# Minimum Product of k Elements (Easy)
# https://www.geeksforgeeks.org/problems/minimum-product-of-k-integers2553/1

import heapq


class Solution:
    def minProduct(self, arr, k):
        mod = 10 ** 9 + 7
        ans = 1
        for value in heapq.nsmallest(k, arr):
            ans = (ans * value) % mod
        return ans
