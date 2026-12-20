# Max Same Consecutive (Easy)
# https://www.geeksforgeeks.org/problems/max-consecutive-one/1

from itertools import groupby

class Solution:
    def maxConsecBits(self, arr):
        return max(len(list(group)) for _, group in groupby(arr))
