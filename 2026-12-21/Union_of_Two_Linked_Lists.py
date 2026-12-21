# Union of Two Linked Lists (Easy)
# https://www.geeksforgeeks.org/problems/union-of-two-linked-list/1
class Solution:
    def makeUnion(self, head1, head2):
        seen = set()
        dummy = Node(0)
        tail = dummy
        for head in (head1, head2):
            cur = head
            while cur:
                if cur.data not in seen:
                    seen.add(cur.data)
                    tail.next = Node(cur.data)
                    tail = tail.next
                cur = cur.next
        return dummy.next
