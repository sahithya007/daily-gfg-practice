# Frequency in Linked List (Easy)
# https://www.geeksforgeeks.org/problems/occurence-of-an-integer-in-a-linked-list/1
# Solved 2026-12-06 — Python 3

class Solution:
    def count(self, head, key):
        cnt = 0
        curr = head
        while curr:
            if curr.data == key:
                cnt += 1
            curr = curr.next
        return cnt
