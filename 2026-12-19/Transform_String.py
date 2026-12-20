# Transform String (Medium)
# https://www.geeksforgeeks.org/problems/transform-string5648/1

class Solution:
    def transform(self, s1, s2):
        from collections import Counter
        if len(s1) != len(s2) or Counter(s1) != Counter(s2):
            return -1
        i = len(s1) - 1
        j = len(s2) - 1
        ans = 0
        while i >= 0:
            if s1[i] == s2[j]:
                i -= 1
                j -= 1
            else:
                i -= 1
                ans += 1
        return ans
