# Ways to Reach Origin (Medium)
# https://www.geeksforgeeks.org/problems/paths-to-reach-origin3850/1
import math

class Solution:
    def ways(self, x: int, y: int) -> int:
        return math.comb(x + y, x) % (10**9 + 7)
