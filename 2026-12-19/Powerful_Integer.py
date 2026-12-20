# Powerful Integer (Medium)
# https://www.geeksforgeeks.org/problems/powerfull-integer--170647/1

class Solution:
    def powerfulInteger(self, arr, k):
        events = []
        for start, end in arr:
            events.append((start, 1))
            events.append((end + 1, -1))
        events.sort()
        cur = 0
        ans = -1
        i = 0
        while i < len(events):
            pos = events[i][0]
            while i < len(events) and events[i][0] == pos:
                cur += events[i][1]
                i += 1
            if cur >= k and i < len(events):
                ans = events[i][0] - 1
        return ans
