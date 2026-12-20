# Predecessor and Successor in BST
# Difficulty: Medium | Topic: Binary Search Tree
# GFG: https://www.geeksforgeeks.org/problems/predecessor-and-successor/1
# Solved: 2026-11-14 | Status: Accepted, 1111/1111 tests | Language: Python 3

'''
Structure of a Binary Search Tree node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
'''

class Solution:
    def findPreSuc(self, root, key):
        pre = None
        suc = None
        cur = root
        while cur:
            if cur.data < key:
                pre = cur
                cur = cur.right
            elif cur.data > key:
                suc = cur
                cur = cur.left
            else:
                if cur.left:
                    node = cur.left
                    while node.right:
                        node = node.right
                    pre = node
                if cur.right:
                    node = cur.right
                    while node.left:
                        node = node.left
                    suc = node
                break
        return [pre, suc]
