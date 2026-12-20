# Column with Max 0s (Easy)
# https://www.geeksforgeeks.org/problems/predict-the-column/1
# Solved 2026-12-08 — Python 3

class Solution:
    def maxZeros(self, arr: list[list[int]]) -> int:
        n = len(arr)
        best_col = -1
        best_count = 0
        for j in range(n):
            count = 0
            for i in range(n):
                if arr[i][j] == 0:
                    count += 1
            # Strict '>' keeps the leftmost column on ties
            if count > best_count:
                best_count = count
                best_col = j
        return best_col
