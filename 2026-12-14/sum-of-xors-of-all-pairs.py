# Sum of XORs of All Pairs (Medium)
# https://www.geeksforgeeks.org/problems/sum-of-xor-of-all-pairs0723/1

class Solution:
    def sumXOR(self, arr):
        n = len(arr)
        return sum((1 << bit) * c * (n - c) for bit in range(31) for c in [sum((x >> bit) & 1 for x in arr)])
