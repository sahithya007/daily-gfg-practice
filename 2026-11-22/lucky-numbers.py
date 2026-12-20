# Lucky Numbers
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/lucky-numbers2911/1
# Tests passed: 1120/1120

class Solution:
    def isLucky(self, n):
        counter = 2
        while counter <= n:
            if n % counter == 0:
                return False
            n -= n // counter
            counter += 1
        return True
