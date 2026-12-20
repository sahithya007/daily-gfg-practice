# Closest in Sorted Array (Easy)
# https://www.geeksforgeeks.org/problems/find-the-closest-number5513/1
# Solved 2026-12-05 — Python 3

class Solution:
    def findClosest(self, arr, k):
        import bisect
        idx = bisect.bisect_left(arr, k)
        candidates = []
        if idx < len(arr):
            candidates.append(arr[idx])
        if idx > 0:
            candidates.append(arr[idx - 1])
        best = candidates[0]
        best_diff = abs(best - k)
        for val in candidates[1:]:
            diff = abs(val - k)
            if diff < best_diff or (diff == best_diff and val > best):
                best = val
                best_diff = diff
        return best
