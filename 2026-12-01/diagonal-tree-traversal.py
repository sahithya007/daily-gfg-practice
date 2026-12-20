# Diagonal Tree Traversal (Medium)
# https://www.geeksforgeeks.org/problems/diagonal-traversal-of-binary-tree/1
# Solved 2026-12-01 — Python 3

'''
Structure of binary tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
from collections import deque
class Solution:
    def diagonal(self, root):
        if not root:
            return []
        res = []
        q = deque([root])
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                while node:
                    res.append(node.data)
                    if node.left:
                        q.append(node.left)
                    node = node.right
        return res
