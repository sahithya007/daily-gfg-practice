# Check k Sorted (Easy)
# https://www.geeksforgeeks.org/problems/k-sorted-array1610/1
class Solution:
    def isKSortedArray(self, arr: list[int], k: int) -> bool:
        sorted_arr = sorted(arr)
        positions = {value: i for i, value in enumerate(sorted_arr)}
        return all(abs(i - positions[value]) <= k for i, value in enumerate(arr))
