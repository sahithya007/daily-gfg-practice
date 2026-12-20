# Subarrays With Equal 1s And 0s (Medium)
# https://www.geeksforgeeks.org/problems/count-subarrays-with-equal-number-of-1s-and-0s-1587115620/1

class Solution:
    def countSubarray(self, arr):
        freq = {0: 1}
        prefix = 0
        ans = 0
        for x in arr:
            prefix += 1 if x == 1 else -1
            ans += freq.get(prefix, 0)
            freq[prefix] = freq.get(prefix, 0) + 1
        return ans
