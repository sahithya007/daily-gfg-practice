# Count Frequent Elements
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/count-element-occurences/1
# Topic: Arrays, Searching
# Tests passed: 1111/1111

from collections import Counter

class Solution:
    def countOccurence(self, arr, k):
        n = len(arr)
        cnt = Counter(arr)
        return sum(1 for v in cnt.values() if v * k > n)
