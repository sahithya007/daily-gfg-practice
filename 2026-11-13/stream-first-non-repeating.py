# Stream First Non-Repeating
# Difficulty: Medium | Topic: Queue / Hashing
# GFG: https://www.geeksforgeeks.org/problems/first-non-repeating-character-in-a-stream1216/1
# Solved: 2026-11-13 | Status: Accepted, 1115/1115 tests | Language: Python 3

from collections import deque


class Solution:
    def firstNonRepeating(self, s):
        freq = {}
        q = deque()
        res = []
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
            q.append(ch)
            while q and freq[q[0]] > 1:
                q.popleft()
            res.append(q[0] if q else '#')
        return ''.join(res)
