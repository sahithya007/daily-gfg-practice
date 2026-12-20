# K Sum Paths
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/k-sum-paths/1
# Solved: 2026-11-19 | Status: Accepted, 1120/1120 tests | Language: Python 3

'''
    Structure of Tree Node
    class Node:
        def __init__(self, val):
            self.data = val
            self.right = None
            self.left = None
'''


class Solution:
    def countAllPaths(self, root, k):
        if root is None:
            return 0
        pref = {0: 1}
        ans = 0
        # Stack entries: (node, prefix_sum_before_node, is_exit)
        stack = [(root, 0, False)]
        while stack:
            node, curr, is_exit = stack.pop()
            if node is None:
                continue
            if is_exit:
                pref[curr] -= 1
                continue
            curr += node.data
            ans += pref.get(curr - k, 0)
            pref[curr] = pref.get(curr, 0) + 1
            stack.append((node, curr, True))
            stack.append((node.right, curr, False))
            stack.append((node.left, curr, False))
        return ans
