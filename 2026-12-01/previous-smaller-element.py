# Previous Smaller Element (Medium)
# https://www.geeksforgeeks.org/problems/previous-smaller-element/1
# Solved 2026-12-01 — Python 3

class Solution:
    def prevSmaller(self, arr):
        res = []
        stack = []
        for x in arr:
            while stack and stack[-1] >= x:
                stack.pop()
            res.append(stack[-1] if stack else -1)
            stack.append(x)
        return res
