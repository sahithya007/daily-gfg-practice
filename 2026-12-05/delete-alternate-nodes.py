# Delete Alternate Nodes (Easy)
# https://www.geeksforgeeks.org/problems/delete-alternate-nodes/1
# Solved 2026-12-05 — Python 3

''' Structure of Linked List Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None'''

class Solution:
    def deleteAlt(self, head):
        curr = head
        while curr is not None and curr.next is not None:
            curr.next = curr.next.next
            curr = curr.next
        return head
