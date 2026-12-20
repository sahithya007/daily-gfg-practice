# Add Binary Strings
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/add-binary-strings3805/1
# Solved: 2026-11-23 (accepted, 1111/1111 test cases)

class Solution:
    def addBinary(self, s1, s2):
        i, j = len(s1) - 1, len(s2) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(s1[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(s2[j]) - 48
                j -= 1
            res.append(str(total % 2))
            carry = total // 2
        ans = ''.join(reversed(res)).lstrip('0')
        return ans if ans else '0'
