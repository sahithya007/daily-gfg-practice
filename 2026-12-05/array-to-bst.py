# Array to BST (Easy)
# https://www.geeksforgeeks.org/problems/array-to-bst4443/1
# Solved 2026-12-05 — Python 3

'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def sortedArrayToBST(self, arr):
        def build(lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            node = Node(arr[mid])
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node
        return build(0, len(arr) - 1)
