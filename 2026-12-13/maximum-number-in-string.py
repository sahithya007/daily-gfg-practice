# Maximum Number in String (Easy)
# https://www.geeksforgeeks.org/problems/extract-maximum2943/1

class Solution:
    def extractMaximum(self, s):
        import re
        nums = [int(x) for x in re.findall(r'\d+', s)]
        return max(nums) if nums else -1
