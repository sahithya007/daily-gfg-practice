# Duplicate Subtree Check (Medium)
# https://www.geeksforgeeks.org/problems/duplicate-subtree-in-binary-tree/1
# Solved 2026-11-30 — Python 3

class Solution:
    def dupSub(self, root):
        seen = {}
        ids = {}
        uid = {}
        sizes = {}
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if node is None:
                continue
            if not visited:
                stack.append((node, True))
                if node.right is not None:
                    stack.append((node.right, False))
                if node.left is not None:
                    stack.append((node.left, False))
            else:
                left_id = uid.get(id(node.left), 0) if node.left is not None else 0
                right_id = uid.get(id(node.right), 0) if node.right is not None else 0
                size = 1 + sizes.get(id(node.left), 0) + sizes.get(id(node.right), 0)
                sizes[id(node)] = size
                key = (node.data, left_id, right_id)
                if key not in ids:
                    ids[key] = len(ids) + 1
                uid[id(node)] = ids[key]
                if size >= 2:
                    if key in seen:
                        return 1
                    seen[key] = 1
        return 0
