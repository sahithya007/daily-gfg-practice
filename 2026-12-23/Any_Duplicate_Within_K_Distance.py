# Any Duplicate Within K Distance (Easy)
# https://www.geeksforgeeks.org/problems/kth-distance3757/1
class Solution:
    def checkWithinK(self, arr, k):
        last = {}
        for i, value in enumerate(arr):
            if value in last and i - last[value] <= k:
                return True
            last[value] = i
        return False
