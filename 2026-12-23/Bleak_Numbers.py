# Bleak Numbers (Medium)
# https://www.geeksforgeeks.org/problems/bleak-numbers1552/1
class Solution:
    def isBleak(self, n: int) -> bool:
        for x in range(max(0, n - 32), n):
            if x + bin(x).count("1") == n:
                return False
        return True
