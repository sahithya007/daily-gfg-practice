# Extra in One of the Two Arrays
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/index-of-an-extra-element/1
# Solved: 2026-11-16 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def findExtra(self, a: list[int], b: list[int]) -> int:
        lo, hi = 0, len(b) - 1
        ans = len(b)
        while lo <= hi:
            mid = (lo + hi) // 2
            if a[mid] == b[mid]:
                lo = mid + 1
            else:
                ans = mid
                hi = mid - 1
        return ans
