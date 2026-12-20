# Segregate Evens and Odds in a Linked List (Medium)
# https://www.geeksforgeeks.org/problems/segregate-even-and-odd-nodes-in-a-linked-list5035/1
# Solved 2026-11-29 — Python 3

class Solution:
    def divide(self, head):
        even_head = even_tail = None
        odd_head = odd_tail = None
        cur = head
        while cur is not None:
            nxt = cur.next
            cur.next = None
            if cur.data % 2 == 0:
                if even_head is None:
                    even_head = even_tail = cur
                else:
                    even_tail.next = cur
                    even_tail = cur
            else:
                if odd_head is None:
                    odd_head = odd_tail = cur
                else:
                    odd_tail.next = cur
                    odd_tail = cur
            cur = nxt
        if even_head is None:
            return odd_head
        even_tail.next = odd_head
        return even_head
