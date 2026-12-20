# Swap Adjacent in Array (Easy)
# https://www.geeksforgeeks.org/problems/need-some-change/1
# Solved 2026-12-03 — Python 3

class Solution:
    def swapElements(self, arr):
        for i in range(len(arr) - 2):
            arr[i], arr[i + 2] = arr[i + 2], arr[i]
