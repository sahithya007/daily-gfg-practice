# Unique Prime Factors in Sorted Order (Easy)
# https://www.geeksforgeeks.org/problems/prime-factors5052/1
# Solved 2026-12-07 — Python 3

class Solution:
    def primeFac(self, n: int) -> list[int]:
        res = []
        d = 2
        while d * d <= n:
            if n % d == 0:
                res.append(d)
                while n % d == 0:
                    n //= d
            d += 1 if d == 2 else 2
        if n > 1:
            res.append(n)
        return res
