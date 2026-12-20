# Count Power Pairs from Two Arrays (Medium)
# https://www.geeksforgeeks.org/problems/number-of-pairs3422/1
# Solved 2026-11-30 — Python 3

class Solution:
    def countPairs(self, a, b):
        from bisect import bisect_right
        b_sorted = sorted(b)
        cnt = {}
        for y in b:
            cnt[y] = cnt.get(y, 0) + 1
        total = 0
        for x in a:
            if x <= 1:
                continue
            idx = bisect_right(b_sorted, x)
            total += len(b_sorted) - idx
            total += cnt.get(1, 0)
            if x == 2:
                total -= cnt.get(3, 0) + cnt.get(4, 0)
            if x == 3:
                total += cnt.get(2, 0)
        return total
