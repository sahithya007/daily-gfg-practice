# Merge Two BSTs (Medium)
# https://www.geeksforgeeks.org/problems/merge-two-bst-s/1
# Solved 2026-11-28 — Python 3

'''
Structure of a Binary Search Tree node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def merge(self, r1: 'Node', r2: 'Node') -> list[int]:
        def inorder(root, out):
            stack = []
            cur = root
            while cur or stack:
                while cur:
                    stack.append(cur)
                    cur = cur.left
                cur = stack.pop()
                out.append(cur.data)
                cur = cur.right
        a, b = [], []
        inorder(r1, a)
        inorder(r2, b)
        res = []
        i = j = 0
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                res.append(a[i])
                i += 1
            else:
                res.append(b[j])
                j += 1
        res.extend(a[i:])
        res.extend(b[j:])
        return res
