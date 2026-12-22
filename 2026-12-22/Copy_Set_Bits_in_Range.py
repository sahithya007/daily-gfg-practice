# Copy Set Bits in Range (Easy)
# https://www.geeksforgeeks.org/problems/copy-set-bits-in-range0623/1
class Solution:
    def setSetBit(self, x: int, y: int, l: int, r: int) -> int:
        if l > r:
            l, r = r, l
        mask = ((1 << (r - l + 1)) - 1) << (l - 1)
        return x | (y & mask)
