# Nearest Multiple of 10 (Easy)
# https://www.geeksforgeeks.org/problems/nearest-multiple-of-102437/1
# Solved 2026-11-28 — Python 3

class Solution:
    def roundToNearest(self, s):
        if not s:
            return s
        last = int(s[-1])
        if last <= 5:
            return s[:-1] + '0'
        prefix = list(s[:-1])
        i = len(prefix) - 1
        carry = 1
        while i >= 0 and carry:
            d = int(prefix[i]) + carry
            carry = d // 10
            prefix[i] = str(d % 10)
            i -= 1
        if carry:
            prefix = ['1'] + prefix
        return ''.join(prefix) + '0'
