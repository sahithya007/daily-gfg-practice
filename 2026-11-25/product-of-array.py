# Product of Array — Easy
# https://www.geeksforgeeks.org/problems/product-of-array-element/1
# Accepted 2026-11-25 (1115/1115 tests), Python 3
class Solution:
    def product(self, arr: list[int]) -> int:
        MOD = 1000000007
        res = 1
        for x in arr:
            res = (res * x) % MOD
        return res
