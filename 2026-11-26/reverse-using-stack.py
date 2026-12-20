# Reverse Using Stack — Easy
# https://www.geeksforgeeks.org/problems/reverse-a-string-using-stack/1
# Accepted 2026-11-26 (300/300 tests), Python 3
class Solution:
    def reverse(self, s: str) -> str:
        stack = []
        for ch in s:
            stack.append(ch)
        res = []
        while stack:
            res.append(stack.pop())
        return "".join(res)
