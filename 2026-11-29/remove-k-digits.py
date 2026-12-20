# Remove K Digits (Medium)
# https://www.geeksforgeeks.org/problems/remove-k-digits/1
# Solved 2026-11-29 — Python 3

class Solution:
    def removeKdig(self, s, k):
        stack = []
        for ch in s:
            while k > 0 and stack and stack[-1] > ch:
                stack.pop()
                k -= 1
            stack.append(ch)
        while k > 0 and stack:
            stack.pop()
            k -= 1
        res = ''.join(stack).lstrip('0')
        return res if res else '0'
