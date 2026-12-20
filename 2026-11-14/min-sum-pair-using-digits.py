# Min Sum Pair using Digits
# Difficulty: Medium | Topic: Greedy / Strings
# GFG: https://www.geeksforgeeks.org/problems/minimum-sum4058/1
# Solved: 2026-11-14 | Status: Accepted, 1111/1111 tests | Language: Python 3

class Solution:
    def minSum(self, arr):
        arr.sort()
        s1 = ''.join(str(d) for d in arr[0::2])
        s2 = ''.join(str(d) for d in arr[1::2])
        i = len(s1) - 1
        j = len(s2) - 1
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
            res.append(chr(total % 10 + 48))
            carry = total // 10
        ans = ''.join(reversed(res)).lstrip('0')
        return ans if ans else '0'
