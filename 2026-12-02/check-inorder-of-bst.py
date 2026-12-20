# Check Inorder of BST (Easy)
# https://www.geeksforgeeks.org/problems/inorder-traversal-and-bst5855/1
# Solved 2026-12-02 — Python 3

class Solution:
    def doesRepresentBST(self, arr):
        for i in range(1, len(arr)):
            if arr[i] <= arr[i-1]:
                return False
        return True
