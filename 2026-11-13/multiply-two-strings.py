# Multiply Two Strings
# Difficulty: Medium | Topic: Strings
# GFG: https://www.geeksforgeeks.org/problems/multiply-two-strings/1
# Solved: 2026-11-13 | Status: Accepted, 1121/1121 tests | Language: Python 3

class Solution:
    def multiplyStrings(self, s1, s2):
        neg = False
        if s1.startswith('-'):
            neg = not neg
            s1 = s1[1:]
        if s2.startswith('-'):
            neg = not neg
            s2 = s2[1:]
        s1 = s1.lstrip('0')
        s2 = s2.lstrip('0')
        if not s1 or not s2:
            return '0'
        a = [ord(c) - 48 for c in reversed(s1)]
        b = [ord(c) - 48 for c in reversed(s2)]
        res = [0] * (len(a) + len(b))
        for i, da in enumerate(a):
            carry = 0
            for j, db in enumerate(b):
                total = res[i + j] + da * db + carry
                res[i + j] = total % 10
                carry = total // 10
            k = i + len(b)
            while carry:
                total = res[k] + carry
                res[k] = total % 10
                carry = total // 10
                k += 1
        while len(res) > 1 and res[-1] == 0:
            res.pop()
        digits = ''.join(str(d) for d in reversed(res))
        return ('-' if neg else '') + digits
