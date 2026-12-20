# Largest With K Swaps
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/largest-number-in-k-swaps-1587115620/1
# Tests passed: 1113/1113

class Solution:
    def findMaximumNum(self, s, k):
        arr = list(s)
        n = len(arr)
        best = [''.join(arr)]
        def dfs(idx, swaps):
            cur = ''.join(arr)
            if cur > best[0]:
                best[0] = cur
            if swaps == 0 or idx >= n:
                return
            max_digit = max(arr[idx:])
            if max_digit == arr[idx]:
                dfs(idx + 1, swaps)
                return
            for j in range(idx + 1, n):
                if arr[j] == max_digit:
                    arr[idx], arr[j] = arr[j], arr[idx]
                    dfs(idx + 1, swaps - 1)
                    arr[idx], arr[j] = arr[j], arr[idx]
        dfs(0, k)
        return best[0]
