# Run Length Encoding (Easy)
# https://www.geeksforgeeks.org/problems/run-length-encoding/1
# Solved 2026-12-05 — Python 3

class Solution:
    def encode(self, s: str) -> str:
        if not s:
            return ""
        res = []
        count = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                count += 1
            else:
                res.append(s[i - 1])
                res.append(str(count))
                count = 1
        res.append(s[-1])
        res.append(str(count))
        return ''.join(res)
