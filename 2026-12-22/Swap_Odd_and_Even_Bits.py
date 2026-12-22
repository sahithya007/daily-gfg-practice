# Swap Odd and Even Bits (Easy)
# https://www.geeksforgeeks.org/problems/swap-all-odd-and-even-bits-1587115621/1
class Solution:
    def swapBits(self, n):
        return ((n & 0x55555555) << 1) | ((n & 0xAAAAAAAA) >> 1)
