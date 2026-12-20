# Split Linked List Into Halves (Easy)
# https://www.geeksforgeeks.org/problems/split-a-circular-linked-list-into-two-halves/1

class Solution:
    def splitList(self, head: 'Node') -> list['Node']:
        if head is None:
            return [None, None]
        nodes = [head]
        curr = head.next
        while curr is not None and curr is not head:
            nodes.append(curr)
            curr = curr.next
        first_size = (len(nodes) + 1) // 2
        first = nodes[:first_size]
        second = nodes[first_size:]
        for part in (first, second):
            if part:
                for i in range(len(part) - 1):
                    part[i].next = part[i + 1]
                part[-1].next = part[0]
        return [first[0] if first else None, second[0] if second else None]
