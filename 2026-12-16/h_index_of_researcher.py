# H-Index of Researcher (Medium)
# https://www.geeksforgeeks.org/problems/find-h-index--165609/1

class Solution:
    def hIndex(self, citations):
        citations.sort(reverse=True)
        h = 0
        for i, c in enumerate(citations, 1):
            if c >= i:
                h = i
            else:
                break
        return h
