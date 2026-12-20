# Container With Most Water (Medium)
# https://www.geeksforgeeks.org/problems/container-with-most-water0535/1

class Solution:
    def maxWater(self, arr):
        i, j = 0, len(arr) - 1
        best = 0
        while i < j:
            best = max(best, min(arr[i], arr[j]) * (j - i))
            if arr[i] < arr[j]:
                i += 1
            else:
                j -= 1
        return best
