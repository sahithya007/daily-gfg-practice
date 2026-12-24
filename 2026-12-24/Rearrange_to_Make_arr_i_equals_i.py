# Rearrange to Make arr[i] = i (Easy)
# https://www.geeksforgeeks.org/problems/rearrange-an-array-such-that-arri-i3618/1
class Solution:
    def modifyArray(self, arr):
        present = set(arr)
        for i in range(len(arr)):
            arr[i] = i if i in present else -1
        return arr
