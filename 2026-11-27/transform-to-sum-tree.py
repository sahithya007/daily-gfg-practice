# Transform to Sum Tree (Easy)
# https://www.geeksforgeeks.org/problems/transform-to-sum-tree/1

class Solution:
    def toSumTree(self, root):
        def solve(node):
            if not node:
                return 0
            old = node.data
            node.data = solve(node.left) + solve(node.right)
            return node.data + old
        solve(root)
