# Rightmost Different Bit
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/rightmost-different-bit-1587115621/1
# Solved: 2026-11-23 (accepted, 1111/1111 test cases)

class Solution:
    def posOfRightMostDiffBit(self,m,n):
        x = m ^ n
        if x == 0:
            return -1
        return (x & -x).bit_length()
