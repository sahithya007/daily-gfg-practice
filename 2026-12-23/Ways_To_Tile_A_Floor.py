# Ways To Tile A Floor (Medium)
# https://www.geeksforgeeks.org/problems/ways-to-tile-a-floor5836/1
class Solution:
    def numberOfWays(self, n):
        a, b = 1, 2
        if n <= 2:
            return n
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b
