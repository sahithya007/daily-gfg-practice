# Postfix Evaluation
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/evaluation-of-postfix-expression1735/1
# Solved: 2026-11-19 | Status: Accepted, 1120/1120 tests | Language: Python 3

class Solution:
    def evaluatePostfix(self, arr):
        st = []
        for tok in arr:
            if tok in ('+', '-', '*', '/', '^'):
                b = st.pop()
                a = st.pop()
                if tok == '+':
                    st.append(a + b)
                elif tok == '-':
                    st.append(a - b)
                elif tok == '*':
                    st.append(a * b)
                elif tok == '/':
                    st.append(a // b)
                else:
                    st.append(a ** b)
            else:
                st.append(int(tok))
        return st[-1]
