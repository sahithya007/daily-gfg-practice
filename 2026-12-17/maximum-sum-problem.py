# Maximum Sum Problem (Easy)
# https://www.geeksforgeeks.org/problems/maximum-sum-problem2211/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def maxSum(self, n: int) -> int:
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def solve(x):
            if x == 0:
                return 0
            return max(x, solve(x // 2) + solve(x // 3) + solve(x // 4))

        return solve(n)
