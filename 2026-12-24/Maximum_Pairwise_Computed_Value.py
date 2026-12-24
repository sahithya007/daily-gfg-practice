# Maximum Pairwise Computed Value (Easy)
# https://www.geeksforgeeks.org/problems/maximum-in-struct-array/1
class Solution:
    def findMax(self, arr):
        return max(height.feet * 12 + height.inches for height in arr)
