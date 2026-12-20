# Maximum Path Sum — Medium
# https://www.geeksforgeeks.org/problems/maximum-path-sum-from-any-node/1
# Accepted 2026-11-24 (320/320 tests), Python 3
''' Structure of binary tree node
class Node:
    def __init__(self,val):
        self.data = val
        self.left = None
        self.right = None
'''
class Solution:
    def findMaxSum(self, root):
        # code here
        self.ans = float('-inf')

        def dfs(node):
            if not node:
                return 0
            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)
            self.ans = max(self.ans, node.data + left + right)
            return node.data + max(left, right)

        dfs(root)
        return self.ans
