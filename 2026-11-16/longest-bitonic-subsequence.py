# Longest Bitonic Subsequence
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/longest-bitonic-subsequence0824/1
# Solved: 2026-11-16 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def longestBitonicSequence(self, n, nums):
        if n < 3:
            return 0
        inc = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    inc[i] = max(inc[i], inc[j] + 1)
        dec = [1] * n
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                if nums[j] < nums[i]:
                    dec[i] = max(dec[i], dec[j] + 1)
        ans = 0
        for i in range(n):
            if inc[i] > 1 and dec[i] > 1:
                ans = max(ans, inc[i] + dec[i] - 1)
        return ans
