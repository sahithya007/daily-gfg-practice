# Node at Given Index (Easy)
# https://www.geeksforgeeks.org/problems/node-at-a-given-index-in-linked-list/1
# Solved 2026-11-29 — Python 3

class Solution:
    def getNode(self, head: 'Node', k: int) -> int:
        cur = head
        idx = 1
        while cur is not None:
            if idx == k:
                return cur.data
            cur = cur.next
            idx += 1
        return -1
