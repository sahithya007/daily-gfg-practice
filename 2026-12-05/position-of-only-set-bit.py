# Position of Only Set Bit (Easy)
# https://www.geeksforgeeks.org/problems/find-position-of-set-bit3706/1
# Solved 2026-12-05 — Python 3

class Solution:
    def findPosition(self, n: int) -> int:
        if n == 0 or (n & (n - 1)) != 0:
            return -1
        return n.bit_length()
