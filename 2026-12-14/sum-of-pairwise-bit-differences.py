# Sum of Pairwise Bit Differences (Medium)
# https://www.geeksforgeeks.org/problems/sum-of-bit-differences2937/1

class Solution:
    def sumBitDifferences(self, arr):
        n = len(arr)
        return sum(2 * c * (n - c) for bit in range(31) for c in [sum((x >> bit) & 1 for x in arr)])
