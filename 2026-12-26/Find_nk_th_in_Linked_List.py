# Find n/k th in Linked list (Easy)
# https://www.geeksforgeeks.org/problems/find-nk-th-node-in-linked-list/1
class Solution:
    def fractionalNode(self, head, k):
        values = []
        cur = head
        while cur:
            values.append(cur.data)
            cur = cur.next
        index = (len(values) + k - 1) // k
        return values[index - 1]
