# Excel Column Name from Number (Medium)
# https://www.geeksforgeeks.org/problems/column-name-from-a-given-column-number4244/1
# Solved 2026-11-30 — Python 3

class Solution:
    def colName(self, n):
        res = []
        while n > 0:
            n -= 1
            res.append(chr(ord('A') + n % 26))
            n //= 26
        return ''.join(reversed(res))
