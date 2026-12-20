# Three Way Partitioning
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/three-way-partitioning/1
# Solved: 2026-11-15 | Status: Accepted, 1012/1012 tests | Language: Python 3

class Solution:
    def threeWayPartition(self, arr: list[int], a: int, b: int) -> None:
        low = 0
        mid = 0
        high = len(arr) - 1
        while mid <= high:
            if arr[mid] < a:
                arr[low], arr[mid] = arr[mid], arr[low]
                low += 1
                mid += 1
            elif arr[mid] > b:
                arr[mid], arr[high] = arr[high], arr[mid]
                high -= 1
            else:
                mid += 1
