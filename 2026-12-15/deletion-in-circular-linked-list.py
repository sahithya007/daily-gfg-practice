# Deletion in Circular Linked List (Medium)
# https://www.geeksforgeeks.org/problems/deletion-and-reverse-in-linked-list/1

class Solution:
    def deleteNode(self, head, key):
        if head is None:
            return None
        if head.data == key:
            if head.next is head:
                return None
            tail = head
            while tail.next is not head:
                tail = tail.next
            tail.next = head.next
            return head.next
        prev = head
        cur = head.next
        while cur is not head:
            if cur.data == key:
                prev.next = cur.next
                break
            prev = cur
            cur = cur.next
        return head
