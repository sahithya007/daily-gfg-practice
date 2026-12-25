# Postfix to Infix Conversion (Medium)
# https://www.geeksforgeeks.org/problems/postfix-to-infix-conversion/1
class Solution:
    def postToInfix(self, s):
        stack = []
        for ch in s:
            if ch in '+-*/%^':
                b = stack.pop()
                a = stack.pop()
                stack.append('(' + a + ch + b + ')')
            else:
                stack.append(ch)
        return stack[-1]
