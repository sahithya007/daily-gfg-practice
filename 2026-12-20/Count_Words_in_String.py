# Count Words in String (Easy)
# https://www.geeksforgeeks.org/problems/count-number-of-words1500/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def countWords(self, s: str) -> int:
        s = s.replace('\\n', ' ').replace('\\t', ' ')
        return len(s.split())
