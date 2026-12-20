# Min Diff Pair (Easy)
# https://www.geeksforgeeks.org/problems/minimum-difference-pair5444/1

class Solution:
    def minDiff(self, arr: list[int]) -> int:
        arr = sorted(arr)
        return min(arr[i] - arr[i - 1] for i in range(1, len(arr)))
