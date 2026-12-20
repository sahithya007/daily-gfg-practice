# Max Product Subset (Medium)
# https://www.geeksforgeeks.org/problems/maximum-product-subset-of-an-array/1

class Solution:
    def findMaxProduct(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        if len(arr) == 1:
            return arr[0]
        negs = [x for x in arr if x < 0]
        poss = [x for x in arr if x > 0]
        zeros = sum(1 for x in arr if x == 0)
        if not poss and len(negs) == 1 and zeros > 0:
            return 0
        if not poss and not negs:
            return 0
        max_neg = max(negs) if negs else None
        skip = len(negs) % 2 == 1
        prod = 1
        used = 0
        skipped = False
        for x in arr:
            if x == 0:
                continue
            if skip and not skipped and x == max_neg:
                skipped = True
                continue
            prod = (prod * (x % MOD)) % MOD
            used += 1
        if used == 0:
            return 0
        return prod % MOD
