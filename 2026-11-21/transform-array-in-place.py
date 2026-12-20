# Transform Array In-Place
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/rearrange-an-array-with-o1-extra-space3142/1
# Topic: Arrays
# Tests passed: 1111/1111

class Solution:
    def arrange(self, arr):
        n = len(arr)
        for i in range(n):
            arr[i] += (arr[arr[i] % n] % n) * n
        for i in range(n):
            arr[i] //= n
