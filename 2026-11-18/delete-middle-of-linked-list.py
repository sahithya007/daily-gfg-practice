# Delete Middle of Linked List
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/delete-middle-of-linked-list/1
# Solved: 2026-11-18 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def deleteMid(self, head):
        if head is None or head.next is None:
            return None
        count = 0
        node = head
        while node:
            count += 1
            node = node.next
        mid = count // 2
        node = head
        for _ in range(mid - 1):
            node = node.next
        node.next = node.next.next
        return head
