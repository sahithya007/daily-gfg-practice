# Sum of Last n in Linked List (Easy)
# https://www.geeksforgeeks.org/problems/find-the-sum-of-last-n-nodes-of-the-linked-list/1

class Solution:
    def sumofNodes(self, head, n):
        values = []
        curr = head
        while curr is not None:
            values.append(curr.data)
            curr = curr.next
        if n >= len(values):
            return sum(values)
        return sum(values[-n:]) if n > 0 else 0
