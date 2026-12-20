# Max Weighted Sum Rotation — Medium
# https://www.geeksforgeeks.org/problems/max-sum-in-the-configuration/1
# Accepted 2026-11-24 (1111/1111 tests), Python 3
class Solution:
    def maxSum(self, arr):
        # Code here
        n = len(arr)
        total = sum(arr)
        cur = sum(i * x for i, x in enumerate(arr))
        ans = cur
        for i in range(n - 1, 0, -1):
            cur = cur + total - n * arr[i]
            ans = max(ans, cur)
        return ans
