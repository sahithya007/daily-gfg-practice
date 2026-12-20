# Target Sum Combinations
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/combination-sum-1587115620/1
# Tests passed: 1111/1111

class Solution:
    def targetSumComb(self, arr: list[int], target: int) -> list[list[int]]:
        arr.sort()
        res = []
        def dfs(start, rem, cur):
            if rem == 0:
                res.append(cur[:])
                return
            for i in range(start, len(arr)):
                if arr[i] > rem:
                    break
                cur.append(arr[i])
                dfs(i, rem - arr[i], cur)
                cur.pop()
        dfs(0, target, [])
        return res
