# Preorder to BST (Medium)
# https://www.geeksforgeeks.org/problems/preorder-to-postorder4423/1

class Solution:
    def preToBST(self, pre):
        if not pre:
            return None
        root = Node(pre[0])
        for value in pre[1:]:
            node = Node(value)
            cur = root
            while True:
                if value < cur.data:
                    if cur.left is None:
                        cur.left = node
                        break
                    cur = cur.left
                else:
                    if cur.right is None:
                        cur.right = node
                        break
                    cur = cur.right
        return root
