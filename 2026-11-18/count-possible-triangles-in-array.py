# Count Possible Triangles in Array
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/count-possible-triangles-1587115620/1
# Solved: 2026-11-18 | Status: Accepted, 1120/1120 tests | Language: Python 3

class Solution:
    def countTriangles(self, arr):
        arr.sort()
        n = len(arr)
        count = 0
        for k in range(n - 1, 1, -1):
            i = 0
            j = k - 1
            while i < j:
                if arr[i] + arr[j] > arr[k]:
                    count += j - i
                    j -= 1
                else:
                    i += 1
        return count
