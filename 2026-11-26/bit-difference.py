# Bit Difference — Easy
# https://www.geeksforgeeks.org/problems/bit-difference-1587115620/1
# Accepted 2026-11-26 (1115/1115 tests), Python 3
class Solution:
    def countBitsFlip(self, a, b):
        return bin(a ^ b).count('1')
