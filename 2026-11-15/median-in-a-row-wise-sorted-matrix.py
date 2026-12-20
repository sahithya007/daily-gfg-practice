# Median in a Row-Wise Sorted Matrix
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/median-in-a-row-wise-sorted-matrix1527/1
# Solved: 2026-11-15 | Status: Accepted, 1117/1117 tests | Language: Python 3

import bisect


class Solution:
    def median(self, mat: list[list[int]]) -> int:
        r = len(mat)
        c = len(mat[0])
        lo = min(row[0] for row in mat)
        hi = max(row[-1] for row in mat)
        want = (r * c + 1) // 2
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            for row in mat:
                cnt += bisect.bisect_right(row, mid)
            if cnt < want:
                lo = mid + 1
            else:
                hi = mid
        return lo
