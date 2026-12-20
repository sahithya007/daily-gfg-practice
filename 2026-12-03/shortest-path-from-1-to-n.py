# Shortest Path From 1 To n (Easy)
# https://www.geeksforgeeks.org/problems/shortest-path-from-1-to-n0156/1
# Solved 2026-12-03 — Python 3

class Solution:
    def minimumStep(self, n):
        steps = 0
        while n > 1:
            if n % 3 == 0:
                n //= 3
            else:
                n -= 1
            steps += 1
        return steps
