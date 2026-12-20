# Stock Buy and Sell - Max one Transaction Allowed
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/buy-stock-2/1
# Solved: 2026-11-17 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def maxProfit(self, prices):
        min_price = float('inf')
        best = 0
        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > best:
                best = price - min_price
        return best
