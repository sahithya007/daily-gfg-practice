# Doubly Linked List from an Array (Easy)
# https://www.geeksforgeeks.org/problems/create-a-doubly-linked-list-from-a-given-array/1
# Solved 2026-12-09 — Python 3

class Solution:
    def createDLL(self, arr):
        if not arr:
            return None
        head = Node(arr[0])
        tail = head
        for value in arr[1:]:
            node = Node(value)
            tail.next = node
            node.prev = tail
            tail = node
        return head
