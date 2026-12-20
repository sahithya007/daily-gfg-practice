# Solid Right Angle Triangle Pattern
# Difficulty: Easy | Topic: Pattern
# GFG: https://www.geeksforgeeks.org/problems/right-angle-triangle-1605685807/1
# Solved: 2026-11-13 | Status: Accepted, 14/14 tests | Language: Python 3

class Solution:
    def printPattern(self, n):
        for i in range(1, n + 1):
            print('* ' * i)
