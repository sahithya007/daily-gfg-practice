# Remaining String (Easy)
# https://www.geeksforgeeks.org/problems/remaining-string3515/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def printString(self, s, ch, count):
        seen = 0
        for i, c in enumerate(s):
            if c == ch:
                seen += 1
                if seen == count:
                    return s[i + 1:]
        return ""
