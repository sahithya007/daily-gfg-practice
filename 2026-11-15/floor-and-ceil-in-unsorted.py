# Floor and Ceil in Unsorted
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/ceil-the-floor2802/1
# Solved: 2026-11-15 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def getFloorAndCeil(self, x: int, arr: list) -> list:
        floor = -1
        ceil = -1
        for v in arr:
            if v <= x and (floor == -1 or v > floor):
                floor = v
            if v >= x and (ceil == -1 or v < ceil):
                ceil = v
        return [floor, ceil]
