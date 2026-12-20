# Flatten Linked List
# Difficulty: Medium | Topic: Linked List
# GFG: https://www.geeksforgeeks.org/problems/flattening-a-linked-list/1
# Solved: 2026-11-13 | Status: Accepted, 1116/1116 tests | Language: Python 3
# Note: a first merge-based attempt timed out at 1115/1116; this accepted
# version collects all nodes, sorts, and relinks via bottom pointers.

'''
    Structure of Linked List Node
    class Node:
        def __init__(self, d):
            self.data=d
            self.next=None
            self.bottom=None
'''


class Solution:
    def flatten(self, head):
        if not head:
            return None
        nodes = []
        cur = head
        while cur:
            nxt = cur.next
            node = cur
            while node:
                nxt_bottom = node.bottom
                node.next = None
                nodes.append(node)
                node = nxt_bottom
            cur = nxt
        nodes.sort(key=lambda x: x.data)
        for i in range(len(nodes) - 1):
            nodes[i].bottom = nodes[i + 1]
            nodes[i].next = None
        nodes[-1].bottom = None
        nodes[-1].next = None
        return nodes[0]
