# Check for Isogram String (Easy)
# https://www.geeksforgeeks.org/problems/check-if-a-string-is-isogram-or-not-1587115620/1

class Solution:
    def isIsogram(self, s):
        return len(set(s)) == len(s)
