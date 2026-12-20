# Counting elements in two arrays (Easy)
# https://www.geeksforgeeks.org/problems/counting-elements-in-two-arrays/1
# Solved 2026-12-01 — Python 3

import bisect
class Solution:
    def countLessEq(self, a, b):
        b.sort()
        return [bisect.bisect_right(b, x) for x in a]
