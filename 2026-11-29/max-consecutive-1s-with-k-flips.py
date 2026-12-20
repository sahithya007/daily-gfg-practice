# Max Consecutive 1's with K Flips (Medium)
# https://www.geeksforgeeks.org/problems/maximize-number-of-1s0905/1
# Solved 2026-11-29 — Python 3

class Solution:
    def maxOnes(self, arr, k):
        left = 0
        zeros = 0
        ans = 0
        for right in range(len(arr)):
            if arr[right] == 0:
                zeros += 1
            while zeros > k:
                if arr[left] == 0:
                    zeros -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans
