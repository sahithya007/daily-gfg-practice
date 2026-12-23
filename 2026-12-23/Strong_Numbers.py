# Strong Numbers (Easy)
# https://www.geeksforgeeks.org/problems/strong-numbers4336/1
import math

class Solution:
    def isStrong(self, n):
        return sum(math.factorial(int(d)) for d in str(n)) == n
