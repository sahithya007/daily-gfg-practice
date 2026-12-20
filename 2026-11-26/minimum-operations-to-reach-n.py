# Minimum Operations to Reach n — Easy
# https://www.geeksforgeeks.org/problems/find-optimum-operation4504/1
# Accepted 2026-11-26 (1120/1120 tests), Python 3
class Solution:
    def minOperation(self, n):
        count = 0
        while n > 0:
            if n % 2 == 0:
                n //= 2
            else:
                n -= 1
            count += 1
        return count
