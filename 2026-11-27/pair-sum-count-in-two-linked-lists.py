# Pair Sum Count in Two Linked Lists (Easy)
# https://www.geeksforgeeks.org/problems/count-pairs-whose-sum-is-equal-to-x/1

class Solution:
    def countPairs(self, head1, head2, x):
        s = set()
        cur = head2
        while cur:
            s.add(cur.data)
            cur = cur.next
        ans = 0
        cur = head1
        while cur:
            if (x - cur.data) in s:
                ans += 1
            cur = cur.next
        return ans
