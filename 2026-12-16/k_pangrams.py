# K-Pangrams (Easy)
# https://www.geeksforgeeks.org/problems/k-pangrams0909/1

class Solution:
    def kPangram(self, s, k):
        letters = [c for c in s if c.isalpha()]
        if len(letters) < 26:
            return False
        missing = 26 - len(set(letters))
        return missing <= k
