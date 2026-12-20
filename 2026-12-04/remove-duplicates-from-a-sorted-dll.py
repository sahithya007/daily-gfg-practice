# Remove duplicates from a sorted DLL (Easy)
# https://www.geeksforgeeks.org/problems/remove-duplicates-from-a-sorted-doubly-linked-list/1
# Solved 2026-12-04 — Python 3

class Solution:
    def removeDuplicates(self, headRef):
        head = headRef
        cur = head
        while cur and cur.next:
            if cur.data == cur.next.data:
                nxt = cur.next.next
                cur.next = nxt
                if nxt:
                    nxt.prev = cur
            else:
                cur = cur.next
        return head
