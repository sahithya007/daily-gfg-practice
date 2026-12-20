# Pair Sum in Sorted Doubly Linked List — Easy
# https://www.geeksforgeeks.org/problems/find-pairs-with-given-sum-in-doubly-linked-list/1
# Accepted 2026-11-25 (1111/1111 tests), Python 3
# Structure of Doubly Linked List Node
'''
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
'''

class Solution:
    def givenSumPairs(self, head, target):
        res = []
        if not head:
            return res
        tail = head
        while tail.next:
            tail = tail.next
        left = head
        right = tail
        while left and right and left != right and right.next != left:
            s = left.data + right.data
            if s == target:
                res.append([left.data, right.data])
                left = left.next
                right = right.prev
            elif s < target:
                left = left.next
            else:
                right = right.prev
        return res
