# Sorted Insert in DLL (Medium)
# https://www.geeksforgeeks.org/problems/insert-in-sorted-way-in-a-sorted-dll/1

class Solution:
    def sortedInsert(self, head, x):
        node = Node(x)
        if head is None:
            return node
        if x <= head.data:
            node.next = head
            head.prev = node
            return node
        cur = head
        while cur.next is not None and cur.next.data < x:
            cur = cur.next
        node.next = cur.next
        node.prev = cur
        if cur.next is not None:
            cur.next.prev = node
        cur.next = node
        return head
