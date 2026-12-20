# Insert in Sorted Circular Linked List
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/sorted-insert-for-circular-linked-list/1
# Topic: Circular Linked List, Linked List
# Tests passed: 1111/1111

'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

class Solution:
    def sortedInsert(self, head, data):
        new_node = Node(data)
        if head is None:
            new_node.next = new_node
            return new_node
        if data <= head.data:
            tail = head
            while tail.next != head:
                tail = tail.next
            tail.next = new_node
            new_node.next = head
            return new_node
        curr = head
        while curr.next != head and curr.next.data < data:
            curr = curr.next
        new_node.next = curr.next
        curr.next = new_node
        return head
