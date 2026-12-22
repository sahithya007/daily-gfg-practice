# Swap Two Nibbles (Easy)
# https://www.geeksforgeeks.org/problems/swap-two-nibbles-in-a-byte0446/1
class Solution:
    def swapNibbles(self, n):
        return ((n & 0x0F) << 4) | ((n & 0xF0) >> 4)
