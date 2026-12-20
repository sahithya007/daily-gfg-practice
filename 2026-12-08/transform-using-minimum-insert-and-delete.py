# Transform using Minimum Insert and Delete (Medium)
# https://www.geeksforgeeks.org/problems/minimum-number-of-deletions-and-insertions0209/1
# Solved 2026-12-08 — Python 3

class Solution:
    def minOperations(self, s1, s2):
        # Answer = len(s1) + len(s2) - 2 * LCS(s1, s2)
        n, m = len(s1), len(s2)
        # Keep the shorter string as the columns for O(min) space
        if m > n:
            s1, s2 = s2, s1
            n, m = m, n
        prev = [0] * (m + 1)
        for i in range(1, n + 1):
            curr = [0] * (m + 1)
            c1 = s1[i - 1]
            for j in range(1, m + 1):
                if c1 == s2[j - 1]:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = prev[j] if prev[j] >= curr[j - 1] else curr[j - 1]
            prev = curr
        lcs = prev[m]
        return n + m - 2 * lcs
