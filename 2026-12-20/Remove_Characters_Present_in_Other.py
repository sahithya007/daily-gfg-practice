# Remove Characters Present in Other (Easy)
# https://www.geeksforgeeks.org/problems/remove-character3815/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def removeChars(self, s1: str, s2: str) -> str:
        banned = set(s2)
        return ''.join(c for c in s1 if c not in banned)
