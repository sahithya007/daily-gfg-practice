# Closest Sum Pair Across Two Arrays (Easy)
# https://www.geeksforgeeks.org/problems/find-the-closest-pair-from-two-arrays4215/1
# Solved 2026-12-08 — Python 3

class Solution:
    def findClosestPair(self, arr1, arr2, x):
        # Two pointers: arr1 ascending, arr2 descending
        i, j = 0, len(arr2) - 1
        best = [arr1[0], arr2[-1]]
        best_diff = abs(arr1[0] + arr2[-1] - x)
        while i < len(arr1) and j >= 0:
            s = arr1[i] + arr2[j]
            diff = abs(s - x)
            if diff < best_diff:
                best_diff = diff
                best = [arr1[i], arr2[j]]
                if diff == 0:
                    break
            if s < x:
                i += 1
            elif s > x:
                j -= 1
            else:
                break
        return best
