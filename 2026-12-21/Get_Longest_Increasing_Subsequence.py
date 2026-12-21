# Get Longest Increasing Subsequence (Medium)
# https://www.geeksforgeeks.org/problems/printing-longest-increasing-subsequence/1
class Solution:
    def getLIS(self, arr):
        vals = sorted(set(arr))
        rank = {v: i + 1 for i, v in enumerate(vals)}
        m = len(vals)
        bit = [0] * (m + 2)
        def query(i):
            res = 0
            while i > 0:
                res = max(res, bit[i])
                i -= i & -i
            return res
        def update(i, val):
            while i <= m:
                if val > bit[i]:
                    bit[i] = val
                i += i & -i
        best = [1] * len(arr)
        for i in range(len(arr) - 1, -1, -1):
            r = rank[arr[i]]
            rev = m - r + 1
            best[i] = query(rev - 1) + 1
            update(rev, best[i])
        need = max(best) if best else 0
        ans = []
        prev = None
        for i, x in enumerate(arr):
            if need == 0:
                break
            if best[i] >= need and (prev is None or x > prev):
                ans.append(x)
                prev = x
                need -= 1
        return ans
