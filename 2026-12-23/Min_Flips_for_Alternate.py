# Min Flips for Alternate (Easy)
# https://www.geeksforgeeks.org/problems/min-number-of-flips3210/1
class Solution:
    def minFlips(self, s):
        flips = sum(1 for i, ch in enumerate(s) if int(ch) != i % 2)
        return min(flips, len(s) - flips)
