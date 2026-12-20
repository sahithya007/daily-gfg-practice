# Construct Tree from Inorder & Preorder
# Difficulty: Medium | Topic: Tree
# GFG: https://www.geeksforgeeks.org/problems/construct-tree-1/1
# Solved: 2026-11-13 | Status: Accepted, 1111/1111 tests | Language: Python 3

'''
    Structure of a Tree Node
    class Node:
        def __init__(self, val):
            self.data = val
            self.right = None
            self.left = None
'''
import sys
sys.setrecursionlimit(10000)


class Solution:
    def buildTree(self, inorder, preorder):
        pos = {v: i for i, v in enumerate(inorder)}
        self.pre_idx = 0

        def build(in_l, in_r):
            if in_l > in_r:
                return None
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = Node(root_val)
            mid = pos[root_val]
            root.left = build(in_l, mid - 1)
            root.right = build(mid + 1, in_r)
            return root

        return build(0, len(inorder) - 1)
