# Smallest Subset with Greater Sum (Easy)
# https://www.geeksforgeeks.org/problems/smallest-subset-with-greater-sum/1
class Solution:
    def minSubset(self, arr):
        arr.sort(reverse=True)
        total = sum(arr)
        selected = 0
        for i, value in enumerate(arr, start=1):
            selected += value
            if selected > total - selected:
                return i
        return len(arr)
