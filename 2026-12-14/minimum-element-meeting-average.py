# Minimum Element Meeting Average (Easy)
# https://www.geeksforgeeks.org/problems/minimum-integer--170647/1

class Solution:
    def minimumInteger(self, arr: list[int]) -> int:
        s = sum(arr)
        n = len(arr)
        return min(x for x in arr if s <= n * x)
