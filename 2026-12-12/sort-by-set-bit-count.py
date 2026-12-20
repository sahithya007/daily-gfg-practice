# Sort by Set Bit Count (Easy)
# https://www.geeksforgeeks.org/problems/sort-by-set-bit-count1153/1

class Solution:
    def sortBySetBitCount(self, arr):
        arr.sort(key=lambda x: bin(x).count('1'), reverse=True)
        return arr
