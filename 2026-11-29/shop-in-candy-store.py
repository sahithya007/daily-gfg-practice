# Shop in Candy Store (Easy)
# https://www.geeksforgeeks.org/problems/shop-in-candy-store1145/1
# Solved 2026-11-29 — Python 3

class Solution:
    def minMaxCandy(self, prices, k):
        prices.sort()
        n = len(prices)
        min_cost = 0
        i, j = 0, n - 1
        while i <= j:
            min_cost += prices[i]
            i += 1
            j -= k
        max_cost = 0
        i, j = 0, n - 1
        while i <= j:
            max_cost += prices[j]
            j -= 1
            i += k
        return [min_cost, max_cost]
