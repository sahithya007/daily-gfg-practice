# Count Subsets with Sum
# Difficulty: Medium | Topic: Dynamic Programming
# GFG: https://www.geeksforgeeks.org/problems/perfect-sum-problem5633/1
# Solved: 2026-11-13 | Status: Accepted, 1116/1116 tests | Language: Python 3

class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:
        dp = [0] * (target + 1)
        dp[0] = 1
        for x in arr:
            if x > target:
                continue
            for s in range(target, x - 1, -1):
                dp[s] += dp[s - x]
        return dp[target]
