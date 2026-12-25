# Binary Tree to Circular DLL (Medium)
# https://www.geeksforgeeks.org/problems/binary-tree-to-cdll/1
class Solution:
    def bTreeToCList(self, root):
        nodes = []
        stack = []
        cur = root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            nodes.append(cur)
            cur = cur.right
        n = len(nodes)
        for i, node in enumerate(nodes):
            node.left = nodes[i - 1]
            node.right = nodes[(i + 1) % n]
        return nodes[0] if nodes else None
