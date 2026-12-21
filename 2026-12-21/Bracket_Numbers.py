# Bracket Numbers (Easy)
# https://www.geeksforgeeks.org/problems/print-bracket-number4058/1
class Solution:
    def bracketNumbers(self, s):
        ans = []
        stack = []
        count = 0
        for ch in s:
            if ch == '(':
                count += 1
                stack.append(count)
                ans.append(count)
            elif ch == ')':
                ans.append(stack.pop())
        return ans
