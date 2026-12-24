# Sorted in Two Swaps (Easy)
# https://www.geeksforgeeks.org/problems/two-swaps--155623/1
class Solution:
    def checkSorted(self, arr):
        n = len(arr)
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or arr[i] == i + 1:
                visited[i] = True
                continue
            cycle_length = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = arr[j] - 1
                cycle_length += 1
            swaps += cycle_length - 1
        return swaps == 0 or swaps == 2
