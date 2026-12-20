# Minimum Repeat to Make Substring (Medium)
# https://www.geeksforgeeks.org/problems/minimum-times-a-has-to-be-repeated-such-that-b-is-a-substring-of-it--170645/1
# Solved 2026-12-06 — Python 3

class Solution:
    def minRepeats(self, s1, s2):
        if not set(s2).issubset(set(s1)):
            return -1
        repeated = s1
        count = 1
        while len(repeated) < len(s2):
            repeated += s1
            count += 1
        if s2 in repeated:
            return count
        repeated += s1
        if s2 in repeated:
            return count + 1
        return -1
