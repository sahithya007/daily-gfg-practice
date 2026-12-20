# Minimum Swaps to Sort
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/minimum-swaps/1
# Solved: 2026-11-15 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def minSwaps(self, arr):
        n = len(arr)
        sorted_arr = sorted(arr)
        pos = {v: i for i, v in enumerate(sorted_arr)}
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or pos[arr[i]] == i:
                continue
            cycle = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = pos[arr[j]]
                cycle += 1
            if cycle > 1:
                swaps += cycle - 1
        return swaps
