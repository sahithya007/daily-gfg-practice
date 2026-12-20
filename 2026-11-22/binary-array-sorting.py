# Binary Array Sorting
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/binary-array-sorting-1587115620/1
# Tests passed: 1111/1111

class Solution:
    def binSort(self, arr):
        zeros = arr.count(0)
        for i in range(len(arr)):
            arr[i] = 0 if i < zeros else 1
