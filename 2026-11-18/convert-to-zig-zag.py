# Convert To Zig-Zag
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/convert-array-into-zig-zag-fashion1638/1
# Solved: 2026-11-18 | Status: Accepted, 1111/1111 tests | Language: Python 3

from typing import List
class Solution:
    def zigZag(self, arr: List[int]) -> None:
        for i in range(len(arr) - 1):
            if i % 2 == 0:
                if arr[i] > arr[i + 1]:
                    arr[i], arr[i + 1] = arr[i + 1], arr[i]
            else:
                if arr[i] < arr[i + 1]:
                    arr[i], arr[i + 1] = arr[i + 1], arr[i]
