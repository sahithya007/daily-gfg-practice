# Minimum Insertions for Palindrome
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/form-a-palindrome2544/1
# Solved: 2026-11-19 | Status: Accepted, 70/70 tests | Language: Python 3

class Solution:
    def findMinInsertions(self, s):
        # Longest palindromic subsequence = LCS(s, reverse(s)),
        # computed with the bit-parallel LCS algorithm.
        rev = s[::-1]
        masks = {}
        for i, ch in enumerate(rev):
            masks[ch] = masks.get(ch, 0) | (1 << i)
        d = 0
        for ch in s:
            common = masks.get(ch, 0)
            u = d | common
            d = (d << 1) | 1
            d = u & ~(u - d)
        lps = bin(d).count('1')
        return len(s) - lps
