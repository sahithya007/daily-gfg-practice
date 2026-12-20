# Insert at Middle of Linked List
# Difficulty: Easy
# GFG: https://www.geeksforgeeks.org/problems/insert-in-middle-of-linked-list/1
# Solved: 2026-11-18 | Status: Accepted, 1115/1115 tests | Language: Python 3

class Solution:
    def insertInMiddle(self, head, x):
        new_node = Node(x)
        if head is None:
            return new_node
        count = 0
        node = head
        while node:
            count += 1
            node = node.next
        steps = (count + 1) // 2
        node = head
        for _ in range(steps - 1):
            node = node.next
        new_node.next = node.next
        node.next = new_node
        return head
