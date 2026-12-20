# Pair Sum Closest to 0 (Medium)
# https://www.geeksforgeeks.org/problems/two-numbers-with-sum-closest-to-zero1737/1
# Solved 2026-12-07 — Python 3

class Solution:
    def closestToZero(self, arr):
        arr.sort()
        l, r = 0, len(arr) - 1
        best = arr[l] + arr[r]
        while l < r:
            s = arr[l] + arr[r]
            if abs(s) < abs(best) or (abs(s) == abs(best) and s > best):
                best = s
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                return 0
        return best
