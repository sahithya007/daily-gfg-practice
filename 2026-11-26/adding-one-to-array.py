# Adding One to Array — Easy
# https://www.geeksforgeeks.org/problems/adding-one2529/1
# Accepted 2026-11-26 (1115/1115 tests), Python 3
class Solution:
    def addOne(self, arr):
        n = len(arr)
        for i in range(n - 1, -1, -1):
            if arr[i] < 9:
                arr[i] += 1
                return arr
            arr[i] = 0
        return [1] + arr
