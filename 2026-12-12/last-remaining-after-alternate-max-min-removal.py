# Last Remaining After Alternate Max-Min Removal (Easy)
# https://www.geeksforgeeks.org/problems/print-the-left-element2009/1

class Solution:
    def leftElement(self, arr):
        arr = sorted(arr)
        lo, hi = 0, len(arr) - 1
        remove_max = True
        while lo < hi:
            if remove_max:
                hi -= 1
            else:
                lo += 1
            remove_max = not remove_max
        return arr[lo]
