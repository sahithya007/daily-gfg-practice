# Swap Kth Nodes from Ends (Medium)
# https://www.geeksforgeeks.org/problems/swap-kth-node-from-beginning-and-kth-node-from-end-in-a-singly-linked-list/1
# Solved 2026-12-08 — Python 3

''' Linked List Node Structure
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
'''
class Solution:
    def swapKth(self, head: 'Node', k: int) -> 'Node':
        # Find the length of the list
        n = 0
        curr = head
        while curr:
            n += 1
            curr = curr.next
        # If k is larger than the list, swapping is not possible
        if k > n:
            return head
        # kth node from the beginning (1-based)
        first = head
        for _ in range(k - 1):
            first = first.next
        # kth node from the end (1-based)
        second = head
        for _ in range(n - k):
            second = second.next
        # Swap their data (same resulting list as swapping the nodes)
        first.data, second.data = second.data, first.data
        return head
