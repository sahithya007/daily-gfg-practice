# Count Sum Pairs in Sorted — Easy
# https://www.geeksforgeeks.org/problems/pair-with-given-sum-in-a-sorted-array4940/1
# Accepted 2026-11-25 (1111/1111 tests), Python 3
class Solution:
    def countPairs(self, arr, target):
        left = 0
        right = len(arr) - 1
        count = 0
        while left < right:
            s = arr[left] + arr[right]
            if s == target:
                if arr[left] == arr[right]:
                    m = right - left + 1
                    count += m * (m - 1) // 2
                    break
                lc = 1
                while left + lc < right and arr[left + lc] == arr[left]:
                    lc += 1
                rc = 1
                while right - rc > left and arr[right - rc] == arr[right]:
                    rc += 1
                count += lc * rc
                left += lc
                right -= rc
            elif s < target:
                left += 1
            else:
                right -= 1
        return count
