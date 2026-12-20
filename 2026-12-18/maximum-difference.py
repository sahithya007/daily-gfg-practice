# Maximum Difference (Medium)
# https://www.geeksforgeeks.org/problems/maximum-difference-1587115620/1
class Solution:
    def findMaxDiff(self, arr):
        n = len(arr)
        left = [0] * n
        right = [0] * n
        stack = []
        for i in range(n):
            while stack and stack[-1] >= arr[i]:
                stack.pop()
            left[i] = stack[-1] if stack else 0
            stack.append(arr[i])
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and stack[-1] >= arr[i]:
                stack.pop()
            right[i] = stack[-1] if stack else 0
            stack.append(arr[i])
        return max((abs(left[i] - right[i]) for i in range(n)), default=0)
