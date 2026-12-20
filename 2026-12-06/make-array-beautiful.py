# Make Array Beautiful (Easy)
# https://www.geeksforgeeks.org/problems/make-the-array-beautiful--170647/1
# Solved 2026-12-06 — Python 3

class Solution:
    def makeBeautiful(self, arr: list[int]) -> list[int]:
        stack = []
        for x in arr:
            if stack and ((stack[-1] < 0) != (x < 0)):
                stack.pop()
            else:
                stack.append(x)
        return stack
