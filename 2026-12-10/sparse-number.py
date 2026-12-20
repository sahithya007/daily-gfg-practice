# Sparse Number (Easy)
# https://www.geeksforgeeks.org/problems/number-is-sparse-or-not-1587115620/1

class Solution:
    def isSparse(self, n):
        return (n & (n << 1)) == 0
