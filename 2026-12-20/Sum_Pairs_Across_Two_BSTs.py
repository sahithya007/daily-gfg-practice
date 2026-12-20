# Sum Pairs Across Two BSTs (Easy)
# https://www.geeksforgeeks.org/problems/brothers-from-different-root/1
# Solved 2026-12-20, Python 3, verified on GeeksforGeeks

class Solution:
    def countPairs(self, root1, root2, x):
        freq = {}
        stack = [root2]
        while stack:
            node = stack.pop()
            if node:
                freq[node.data] = freq.get(node.data, 0) + 1
                stack.append(node.left)
                stack.append(node.right)
        ans = 0
        stack = [root1]
        while stack:
            node = stack.pop()
            if node:
                ans += freq.get(x - node.data, 0)
                stack.append(node.left)
                stack.append(node.right)
        return ans
