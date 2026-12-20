# Partitions with Given Difference
# Difficulty: Medium | Topic: Dynamic Programming
# GFG: https://www.geeksforgeeks.org/problems/partitions-with-given-difference/1
# Solved: 2026-11-13 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def countPartitions(self, arr, diff):
        total = sum(arr)
        if total < diff or (total + diff) % 2 == 1:
            return 0
        target = (total + diff) // 2
        dp = [0] * (target + 1)
        dp[0] = 1
        for x in arr:
            if x > target:
                continue
            for s in range(target, x - 1, -1):
                dp[s] += dp[s - x]
        return dp[target]
