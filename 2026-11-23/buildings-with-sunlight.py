# Buildings with Sunlight
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/buildings-receiving-sunlight3032/1
# Solved: 2026-11-23 (accepted, 1112/1112 test cases)

class Solution:
    def visibleBuildings(self, arr):
        count = 0
        max_h = 0
        for h in arr:
            if h >= max_h:
                count += 1
                max_h = h
        return count
