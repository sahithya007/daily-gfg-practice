# Merge K Sorted Linked Lists — Medium
# https://www.geeksforgeeks.org/problems/merge-k-sorted-linked-lists/1
# Accepted 2026-11-24 (1112/1112 tests), Python 3
import heapq

''' Linked List Node Structure
class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
'''
class Solution:
    def mergeKLists(self, arr: list['Node']) -> 'Node':
        # code here
        heap = []
        for i, node in enumerate(arr):
            if node:
                heapq.heappush(heap, (node.data, i, node))
        head = None
        tail = None
        while heap:
            _, i, node = heapq.heappop(heap)
            if head is None:
                head = tail = node
            else:
                tail.next = node
                tail = node
            if node.next:
                heapq.heappush(heap, (node.next.data, i, node.next))
        return head
