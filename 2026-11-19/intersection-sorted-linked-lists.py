# Intersection Sorted Linked Lists
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/intersection-of-two-sorted-linked-lists/1
# Solved: 2026-11-19 | Status: Accepted, 1112/1112 tests | Language: Python 3

'''
Structure of a Linked list Node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''


class Solution:
    def findIntersection(self, head1, head2):
        dummy = Node(0)
        tail = dummy
        while head1 is not None and head2 is not None:
            if head1.data < head2.data:
                head1 = head1.next
            elif head1.data > head2.data:
                head2 = head2.next
            else:
                tail.next = Node(head1.data)
                tail = tail.next
                head1 = head1.next
                head2 = head2.next
        return dummy.next
