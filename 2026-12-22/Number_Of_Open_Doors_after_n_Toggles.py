# Number Of Open Doors after n Toggles (Easy)
# https://www.geeksforgeeks.org/problems/number-of-open-doors1552/1
import math

class Solution:
    def noOfOpenDoors(self, n):
        return math.isqrt(n)
