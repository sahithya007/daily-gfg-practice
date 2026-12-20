# Sum Nodes on Longest Path — Medium
# https://www.geeksforgeeks.org/problems/sum-of-the-longest-bloodline-of-a-tree/1
# Accepted 2026-11-24 (1116/1116 tests), Python 3
''' Binary Tree Node Structure
class Node:
    def __init__(self, val):
        self.data=val
        self.left=None
        self.right=None
'''
class Solution:
    def sumOfLongRootToLeafPath(self, root: 'Node') -> int:
        #code here
        def dfs(node):
            if not node:
                return (0, 0)
            if not node.left and not node.right:
                return (1, node.data)
            l_len, l_sum = dfs(node.left)
            r_len, r_sum = dfs(node.right)
            if l_len > r_len:
                return (l_len + 1, l_sum + node.data)
            if r_len > l_len:
                return (r_len + 1, r_sum + node.data)
            return (l_len + 1, max(l_sum, r_sum) + node.data)
        return dfs(root)[1]
