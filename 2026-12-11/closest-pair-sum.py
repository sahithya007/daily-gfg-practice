# Closest Pair Sum (Easy)
# https://www.geeksforgeeks.org/problems/pair-in-array-whose-sum-is-closest-to-x1124/1

class Solution:
    def sumClosest(self, arr, target):
        if len(arr) < 2:
            return []
        arr.sort()
        left, right = 0, len(arr) - 1
        best = None
        best_diff = None
        while left < right:
            total = arr[left] + arr[right]
            diff = abs(total - target)
            if best is None or diff < best_diff or (diff == best_diff and arr[right] - arr[left] > best[1] - best[0]):
                best = [arr[left], arr[right]]
                best_diff = diff
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                left += 1
                right -= 1
        return best if best is not None else []
