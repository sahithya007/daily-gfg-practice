# First and Last in Unosrted (Easy)
# https://www.geeksforgeeks.org/problems/find-index4752/1
# Solved 2026-11-28 — Python 3

class Solution:
    def findIndex(self, arr, key):
        first = -1
        last = -1
        for i, v in enumerate(arr):
            if v == key:
                if first == -1:
                    first = i
                last = i
        return [first, last]
