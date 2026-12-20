# Nodes Without Sibling
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/print-all-nodes-that-dont-have-sibling/1
# Solved: 2026-11-15 | Status: Accepted, 1115/1115 tests | Language: Python 3

"""
Definition of Tree Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
"""


class Solution:
    def noSibling(self, root):
        res = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            if node.left is None and node.right is not None:
                res.append(node.right.data)
            elif node.right is None and node.left is not None:
                res.append(node.left.data)
            if node.left is not None:
                stack.append(node.left)
            if node.right is not None:
                stack.append(node.right)
        if not res:
            return [-1]
        return sorted(res)
