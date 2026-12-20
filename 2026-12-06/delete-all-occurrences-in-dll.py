# Delete All Occurrences in DLL (Medium)
# https://www.geeksforgeeks.org/problems/delete-all-occurrences-of-a-given-key-in-a-doubly-linked-list/1
# Solved 2026-12-06 — Python 3

class Solution:
    def deleteAllOccurOfX(self, head, x):
        curr = head
        while curr:
            nxt = curr.next
            if curr.data == x:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    head = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
            curr = nxt
        return head
