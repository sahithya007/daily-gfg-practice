# Largest Subarray of Equal 0's and 1's
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/largest-subarray-of-0s-and-1s/1
# Topics: sliding-window, Hash
# Tests passed: 1115/1115

class Solution:
    def maxLen(self, arr):
        first = {0: -1}
        prefix = 0
        best = 0
        for i, x in enumerate(arr):
            prefix += 1 if x == 1 else -1
            if prefix in first:
                best = max(best, i - first[prefix])
            else:
                first[prefix] = i
        return best
