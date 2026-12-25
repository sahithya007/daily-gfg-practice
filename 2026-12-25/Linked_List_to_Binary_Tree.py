# Linked List to Binary Tree (Medium)
# https://www.geeksforgeeks.org/problems/make-binary-tree/1
class Solution:
    def linkedListToBinaryTree(self, head):
        vals = []
        cur = head
        while cur:
            vals.append(cur.data)
            cur = cur.next
        nodes = [Node(v) for v in vals]
        for i, node in enumerate(nodes):
            if 2 * i + 1 < len(nodes):
                node.left = nodes[2 * i + 1]
            if 2 * i + 2 < len(nodes):
                node.right = nodes[2 * i + 2]
        return nodes[0] if nodes else None
