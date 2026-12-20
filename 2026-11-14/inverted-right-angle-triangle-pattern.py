# Inverted Right Angle Triangle Pattern
# Difficulty: Easy | Topic: Pattern printing
# GFG: https://www.geeksforgeeks.org/problems/inverted-right-angletriangle-1605691171--104349/1
# Solved: 2026-11-14 | Status: Accepted, 20/20 tests | Language: Python 3

class Solution:
    def rightPattern(self, n: int) -> None:
        for i in range(n, 0, -1):
            print('*' * i)
