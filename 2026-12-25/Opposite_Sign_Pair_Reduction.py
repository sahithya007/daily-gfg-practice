# Opposite Sign Pair Reduction (Medium)
# https://www.geeksforgeeks.org/problems/opposite-sign-pair-reduction/1
class Solution:
    def reducePairs(self, arr):
        stack = []
        for x in arr:
            cur = x
            while stack and (stack[-1] > 0) != (cur > 0):
                if abs(stack[-1]) == abs(cur):
                    stack.pop()
                    cur = None
                    break
                elif abs(cur) > abs(stack[-1]):
                    stack.pop()
                else:
                    cur = None
                    break
            if cur is not None:
                stack.append(cur)
        return stack
