# Sum Two Large Numbers
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/sum-of-numbers-or-number1219/1
# Solved: 2026-11-19 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def findSum(self, s1, s2):
        i = len(s1) - 1
        j = len(s2) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            d1 = ord(s1[i]) - 48 if i >= 0 else 0
            d2 = ord(s2[j]) - 48 if j >= 0 else 0
            total = d1 + d2 + carry
            res.append(chr(total % 10 + 48))
            carry = total // 10
            i -= 1
            j -= 1
        ans = ''.join(reversed(res)).lstrip('0')
        return ans if ans else '0'
