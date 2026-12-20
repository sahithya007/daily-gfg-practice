# Sum All Substrings of Number (Medium)
# https://www.geeksforgeeks.org/problems/sum-of-all-substrings-of-a-number-1587115621/1

class Solution:
    def sumSubstrings(self, s):
        total = 0
        ending_here = 0
        for index, char in enumerate(s):
            digit = int(char)
            ending_here = ending_here * 10 + digit * (index + 1)
            total += ending_here
        return total
