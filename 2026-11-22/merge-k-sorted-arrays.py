# Merge k Sorted Arrays
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/merge-k-sorted-arrays/1
# Tests passed: 1112/1112

class Solution:
    def mergeArrays(self, mat):
        res = []
        for row in mat:
            res.extend(row)
        res.sort()
        return res
