# Maximize Adjacent Diff Sum in Circular (Easy)
# https://www.geeksforgeeks.org/problems/swap-and-maximize5859/1
class Solution:
    def maxSum(self, arr):
        arr.sort()
        n = len(arr)
        arranged = []
        i = 0
        j = n - 1
        while i <= j:
            arranged.append(arr[i])
            if i != j:
                arranged.append(arr[j])
            i += 1
            j -= 1
        total = 0
        for i in range(n):
            total += abs(arranged[i] - arranged[(i + 1) % n])
        return total
