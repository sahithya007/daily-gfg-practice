# Greatest on Right Side (Easy)
# https://www.geeksforgeeks.org/problems/greater-on-right-side4305/1
class Solution:
    def nextGreatest(self, arr):
        greatest = -1
        for i in range(len(arr) - 1, -1, -1):
            current = arr[i]
            arr[i] = greatest
            greatest = max(greatest, current)
        return arr
