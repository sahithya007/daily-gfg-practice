# Vertical Tree Traversal
# Difficulty: Medium | Topic: Tree
# GFG: https://www.geeksforgeeks.org/problems/print-a-binary-tree-in-vertical-order/1
# Solved: 2026-11-13 | Status: Accepted, 1112/1112 tests | Language: Python 3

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
    def verticalOrder(self, root):
        if not root:
            return []
        cols = {}
        q = deque([(root, 0)])
        while q:
            node, hd = q.popleft()
            cols.setdefault(hd, []).append(node.data)
            if node.left:
                q.append((node.left, hd - 1))
            if node.right:
                q.append((node.right, hd + 1))
        return [cols[hd] for hd in sorted(cols)]
