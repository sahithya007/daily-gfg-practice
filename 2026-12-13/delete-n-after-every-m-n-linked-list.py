# Delete n After Every m n Linked List (Easy)
# https://www.geeksforgeeks.org/problems/delete-n-nodes-after-m-nodes-of-a-linked-list/1

class Solution:
    def linkDelete(self, head: 'Node', n: int, m: int) -> None:
        curr = head
        while curr is not None:
            for _ in range(m - 1):
                if curr is None:
                    break
                curr = curr.next
            if curr is None:
                break
            temp = curr.next
            for _ in range(n):
                if temp is None:
                    break
                temp = temp.next
            curr.next = temp
            curr = temp
