# Sum Numbers in String (Easy)
# https://www.geeksforgeeks.org/problems/sum-of-numbers-in-string-1587115621/1

class Solution:
    def findSum(self, s):
        import re
        return sum(int(x) for x in re.findall(r'\d+', s))
