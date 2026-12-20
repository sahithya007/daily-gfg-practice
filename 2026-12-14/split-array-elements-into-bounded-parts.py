# Split Array Elements into Bounded Parts (Easy)
# https://www.geeksforgeeks.org/problems/total-count2415/1

class Solution:
    def totalCount(self, k, arr):
        return sum((x + k - 1) // k for x in arr)
