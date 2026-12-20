# Max Sum of 2 Smallest Across Subarrays
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/max-sum-in-sub-arrays0824/1
# Solved: 2026-11-17 | Status: Accepted, 1120/1120 tests | Language: Python 3

class Solution:
    def maxSum(self, arr):
        # The optimum is always attained by a length-2 subarray:
        # for any longer subarray, the element next to its smallest
        # element is at least its second smallest, so that adjacent
        # pair scores at least as much.
        return max(arr[i] + arr[i + 1] for i in range(len(arr) - 1))
