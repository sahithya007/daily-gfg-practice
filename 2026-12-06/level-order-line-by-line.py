# Level Order Line by Line (Easy)
# https://www.geeksforgeeks.org/problems/level-order-traversal-line-by-line/1
# Solved 2026-12-06 — Python 3

from collections import deque
class Solution:
    def levelOrder(self, root):
        if root is None:
            return []
        result = []
        q = deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.data)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            result.append(level)
        return result
