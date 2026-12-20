# Median of BST (Medium)
# https://www.geeksforgeeks.org/problems/median-of-bst/1
# Solved 2026-11-28 — Python 3

''' Binary Tree Node Structure
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def findMedian(self, root: 'Node') -> int:
        vals = []
        stack = []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            vals.append(cur.data)
            cur = cur.right
        n = len(vals)
        if n % 2 == 1:
            return vals[n // 2]
        return vals[n // 2 - 1]
