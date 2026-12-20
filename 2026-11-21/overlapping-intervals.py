# Overlapping Intervals
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/overlapping-intervals--170633/1
# Topics: Arrays, Hash, Sorting
# Tests passed: 1111/1111

class Solution:
    def mergeOverlap(self, arr):
        arr.sort(key=lambda x: x[0])
        merged = []
        for start, end in arr:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
