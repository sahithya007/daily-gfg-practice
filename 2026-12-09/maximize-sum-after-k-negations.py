# Maximize Sum After k Negations (Easy)
# https://www.geeksforgeeks.org/problems/maximize-sum-after-k-negations1149/1
# Solved 2026-12-09 — Python 3

class Solution:
    def maximizeSum(self, arr: list[int], k: int) -> int:
        arr = sorted(arr)
        for i in range(len(arr)):
            if k == 0 or arr[i] >= 0:
                break
            arr[i] = -arr[i]
            k -= 1
        total = sum(arr)
        if k % 2 == 1:
            total -= 2 * min(abs(x) for x in arr)
        return total
