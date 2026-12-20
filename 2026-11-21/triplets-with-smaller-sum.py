# Triplets with Smaller Sum
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/count-triplets-with-sum-smaller-than-x5549/1
# Topics: two-pointer-algorithm, Arrays
# Tests passed: 580/580

class Solution:
    def countTriplets(self, sum, arr):
        arr.sort()
        n = len(arr)
        count = 0
        for i in range(n - 2):
            lo, hi = i + 1, n - 1
            while lo < hi:
                if arr[i] + arr[lo] + arr[hi] < sum:
                    count += hi - lo
                    lo += 1
                else:
                    hi -= 1
        return count
