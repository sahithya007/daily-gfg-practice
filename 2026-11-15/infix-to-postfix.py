# Infix to Postfix
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/infix-to-postfix-1587115620/1
# Solved: 2026-11-15 | Status: Accepted, 1140/1140 tests | Language: Python 3

class Solution:
    def infixToPostfix(self, s):
        prec = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        out = []
        st = []
        for ch in s:
            if ch.isalnum():
                out.append(ch)
            elif ch == '(':
                st.append(ch)
            elif ch == ')':
                while st and st[-1] != '(':
                    out.append(st.pop())
                if st:
                    st.pop()
            else:
                while st and st[-1] != '(' and (prec[st[-1]] > prec[ch] or (prec[st[-1]] == prec[ch] and ch != '^')):
                    out.append(st.pop())
                st.append(ch)
        while st:
            out.append(st.pop())
        return ''.join(out)
