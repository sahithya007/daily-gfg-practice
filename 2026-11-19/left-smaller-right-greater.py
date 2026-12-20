# Left Smaller Right Greater
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/unsorted-array4925/1
# Solved: 2026-11-19 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def findElement(self, arr):
        n = len(arr)
        if n < 3:
            return -1
        right_min = [0] * n
        right_min[n - 1] = arr[n - 1]
        for i in range(n - 2, -1, -1):
            right_min[i] = min(arr[i], right_min[i + 1])
        left_max = arr[0]
        for i in range(1, n - 1):
            if left_max <= arr[i] <= right_min[i + 1]:
                return arr[i]
            left_max = max(left_max, arr[i])
        return -1
