# Count Nodes at Distance K From Leaf (Medium)
# https://www.geeksforgeeks.org/problems/node-at-distance/1
# Solved 2026-12-09 — Python 3

class Solution:
    def kthFromLeaf(self, root, k):
        special = set()
        path = []
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if node is None:
                continue
            if visited:
                path.pop()
                continue
            path.append(node)
            stack.append((node, True))
            if node.left is None and node.right is None:
                if len(path) > k:
                    special.add(id(path[-k - 1]))
            else:
                stack.append((node.right, False))
                stack.append((node.left, False))
        return len(special)
