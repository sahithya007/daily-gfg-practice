# Remove Every k'th in Linked List (Easy)
# https://www.geeksforgeeks.org/problems/remove-every-kth-node/1
# Solved 2026-11-30 — Python 3

class Solution:
    def deleteK(self, head, k):
        if head is None or k == 1:
            return None
        prev = None
        curr = head
        idx = 1
        while curr is not None:
            nxt = curr.next
            if idx % k == 0:
                prev.next = nxt
            else:
                prev = curr
            curr = nxt
            idx += 1
        return head
