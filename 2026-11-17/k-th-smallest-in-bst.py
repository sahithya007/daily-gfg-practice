# k-th Smallest in BST
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/find-k-th-smallest-element-in-bst/1
# Solved: 2026-11-17 | Status: Accepted, 1111/1111 tests | Language: Python 3

'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def kthSmallest(self, root, k):
        stack = []
        node = root
        count = 0
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            count += 1
            if count == k:
                return node.data
            node = node.right
        return -1
