# First Node of Loop in Linked List (Medium)
# https://www.geeksforgeeks.org/problems/find-the-first-node-of-loop-in-linked-list--170645/1
# Solved 2026-11-29 — Python 3

class Solution:
    def cycleStart(self, head):
        slow = head
        fast = head
        has_loop = False
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                has_loop = True
                break
        if not has_loop:
            return -1
        slow = head
        while slow is not fast:
            slow = slow.next
            fast = fast.next
        return slow.data
