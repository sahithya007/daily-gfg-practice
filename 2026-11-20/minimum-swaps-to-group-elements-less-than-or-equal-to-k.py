# Minimum Swaps to Group Elements <= K
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/minimum-swaps-required-to-bring-all-elements-less-than-or-equal-to-k-together4847/1
# Topic: Arrays, Prefix Sum, sliding-window
# Tests passed: 1112/1112

class Solution:
    def minSwap(self, arr, k):
        good = sum(1 for x in arr if x <= k)
        if good == 0:
            return 0
        bad = sum(1 for x in arr[:good] if x > k)
        ans = bad
        for i in range(good, len(arr)):
            if arr[i - good] > k:
                bad -= 1
            if arr[i] > k:
                bad += 1
            ans = min(ans, bad)
        return ans
