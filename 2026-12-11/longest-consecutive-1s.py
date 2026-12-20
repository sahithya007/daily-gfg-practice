# Longest Consecutive 1's (Easy)
# https://www.geeksforgeeks.org/problems/longest-consecutive-1s-1587115620/1

class Solution:
    def maxConsecutiveOnes(self, n):
        longest = 0
        current = 0
        while n > 0:
            if n & 1:
                current += 1
                longest = max(longest, current)
            else:
                current = 0
            n >>= 1
        return longest
