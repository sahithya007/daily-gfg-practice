# Binary Tree to BST (Easy)
# https://www.geeksforgeeks.org/problems/binary-tree-to-bst/1
# Solved 2026-12-09 — Python 3

class Solution:
    def binaryTreeToBST(self, root):
        values = []
        stack = []
        cur = root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            values.append(cur.data)
            cur = cur.right
        values.sort()
        index = 0
        cur = root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            cur.data = values[index]
            index += 1
            cur = cur.right
        return root
