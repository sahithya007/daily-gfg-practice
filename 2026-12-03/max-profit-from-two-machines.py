# Max Profit from Two Machines (Easy)
# https://www.geeksforgeeks.org/problems/max-profit-from-two-machines/1
# Solved 2026-12-03 — Python 3

class Solution:
    def maxProfit(self, x, y, a, b):
        n = len(a)
        diffs = sorted((av - bv for av, bv in zip(a, b)), reverse=True)
        base = sum(b)
        pref = 0
        best = None
        lo = max(0, n - y)
        hi = min(x, n)
        for k in range(n + 1):
            if lo <= k <= hi:
                val = base + pref
                if best is None or val > best:
                    best = val
            if k < n:
                pref += diffs[k]
        return best
