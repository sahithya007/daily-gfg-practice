# Decimal Equivalent of Binary Linked List (Easy)
# https://www.geeksforgeeks.org/problems/decimal-equivalent-of-binary-linked-list/1

class Solution:
    def decimalValue(self, head: 'Node') -> int:
        mod = 10 ** 9 + 7
        ans = 0
        curr = head
        while curr is not None:
            ans = (ans * 2 + curr.data) % mod
            curr = curr.next
        return ans
