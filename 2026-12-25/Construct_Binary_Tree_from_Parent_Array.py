# Construct Binary Tree from Parent Array (Medium)
# https://www.geeksforgeeks.org/problems/construct-binary-tree-from-parent-array/1
class Solution:
    def createTree(self, parent):
        nodes = [Node(i) for i in range(len(parent))]
        root = None
        for i, p in enumerate(parent):
            if p == -1:
                root = nodes[i]
            elif nodes[p].left is None:
                nodes[p].left = nodes[i]
            else:
                nodes[p].right = nodes[i]
        return root
