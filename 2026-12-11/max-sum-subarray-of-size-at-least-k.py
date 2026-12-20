# Max Sum Subarray of Size at least K (Medium)
# https://www.geeksforgeeks.org/problems/largest-sum-subarray-of-size-at-least-k3121/1

class Solution:
    def maxSumWithK(self, arr, k):
        window = sum(arr[:k])
        best = window
        best_ending = window
        for index in range(k, len(arr)):
            window += arr[index] - arr[index - k]
            best_ending = max(window, best_ending + arr[index])
            best = max(best, best_ending)
        return best
