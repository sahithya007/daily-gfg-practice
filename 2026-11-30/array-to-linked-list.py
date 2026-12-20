# Array to Linked List (Easy)
# https://www.geeksforgeeks.org/problems/introduction-to-linked-list/1
# Solved 2026-11-30 — Python 3

class Solution:
    def arrayToList(self, arr: list[int]) -> 'Node':
        dummy = Node(0)
        curr = dummy
        for val in arr:
            curr.next = Node(val)
            curr = curr.next
        return dummy.next
