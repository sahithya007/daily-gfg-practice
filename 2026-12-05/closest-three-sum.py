# Closest Three Sum (Medium)
# https://www.geeksforgeeks.org/problems/three-sum-closest/1
# Solved 2026-12-05 — Python 3

class Solution:
    def closest3Sum(self, arr, target):
        arr.sort()
        n = len(arr)
        best = arr[0] + arr[1] + arr[2]
        best_diff = abs(best - target)
        for i in range(n - 2):
            l = i + 1
            r = n - 1
            while l < r:
                s = arr[i] + arr[l] + arr[r]
                diff = abs(s - target)
                if diff < best_diff or (diff == best_diff and s > best):
                    best = s
                    best_diff = diff
                    if best_diff == 0:
                        return best
                if s < target:
                    l += 1
                elif s > target:
                    r -= 1
                else:
                    return s
        return best
