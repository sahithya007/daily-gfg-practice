# Single in Array of Triples (Medium)
# https://www.geeksforgeeks.org/problems/find-element-occuring-once-when-all-other-are-present-thrice/1

from collections import Counter

class Solution:
    def getSingle(self, arr):
        return next(x for x, c in Counter(arr).items() if c == 1)
