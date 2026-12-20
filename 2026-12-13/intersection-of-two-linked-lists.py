# Intersection of Two Linked Lists (Easy)
# https://www.geeksforgeeks.org/problems/intersection-of-two-linked-list/1

class Node:
    def __init__(self, val):
        self.data = val
        self.next = None


class Solution:
    def findIntersection(self, head1, head2):
        values2 = set()
        curr = head2
        while curr is not None:
            values2.add(curr.data)
            curr = curr.next
        dummy = Node(0)
        tail = dummy
        curr = head1
        while curr is not None:
            if curr.data in values2:
                tail.next = Node(curr.data)
                tail = tail.next
            curr = curr.next
        return dummy.next
