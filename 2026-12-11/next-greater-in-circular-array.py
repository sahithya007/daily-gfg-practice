# Next Greater in Circular Array (Medium)
# https://www.geeksforgeeks.org/problems/next-greater-element/1

class Solution:
    def nextGreater(self, arr):
        n = len(arr)
        result = [-1] * n
        stack = []
        for index in range(2 * n - 1, -1, -1):
            value = arr[index % n]
            while stack and stack[-1] <= value:
                stack.pop()
            if index < n and stack:
                result[index] = stack[-1]
            stack.append(value)
        return result
