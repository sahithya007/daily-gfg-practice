# Subarrays Product Less than K — Medium
# https://www.geeksforgeeks.org/problems/count-the-subarrays-having-product-less-than-k1708/1
# Accepted 2026-11-25 (1113/1113 tests), Python 3
class Solution:
    def countSubarray(self, arr, k):
        if k <= 1:
            return 0
        prod = 1
        left = 0
        count = 0
        for right, x in enumerate(arr):
            prod *= x
            while prod >= k and left <= right:
                prod //= arr[left]
                left += 1
            count += right - left + 1
        return count
