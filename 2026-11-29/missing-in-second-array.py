# Missing in Second Array (Easy)
# https://www.geeksforgeeks.org/problems/in-first-but-second5423/1
# Solved 2026-11-29 — Python 3

class Solution:
    def findMissing(self, a, b):
        s = set(b)
        return [x for x in a if x not in s]
