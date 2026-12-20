# Two Words Minimum Distance (Easy)
# https://www.geeksforgeeks.org/problems/closest-strings0611/1

class Solution:
    def shortestDistance(self, s, word1, word2):
        last1 = last2 = -1
        ans = None
        for i, word in enumerate(s):
            if word == word1:
                if word1 == word2 and last1 != -1:
                    ans = i - last1 if ans is None else min(ans, i - last1)
                last1 = i
                if last2 != -1:
                    ans = i - last2 if ans is None else min(ans, i - last2)
            elif word == word2:
                last2 = i
                if last1 != -1:
                    ans = i - last1 if ans is None else min(ans, i - last1)
        return -1 if ans is None else ans
