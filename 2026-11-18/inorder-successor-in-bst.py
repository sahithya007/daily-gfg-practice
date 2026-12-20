# Inorder Successor in BST
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/inorder-successor-in-bst/1
# Solved: 2026-11-18 | Status: Accepted, 1111/1111 tests | Language: Python 3

'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def inOrderSuccessor(self, root, k):
        target = k.data if hasattr(k, 'data') else k
        succ = None
        node = root
        while node:
            if target < node.data:
                succ = node
                node = node.left
            elif target > node.data:
                node = node.right
            else:
                if node.right:
                    temp = node.right
                    while temp.left:
                        temp = temp.left
                    succ = temp
                break
        return succ.data if succ else -1
