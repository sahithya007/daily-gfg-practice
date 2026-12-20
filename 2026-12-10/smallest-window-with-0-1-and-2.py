# Smallest Window With 0, 1 and 2 (Easy)
# https://www.geeksforgeeks.org/problems/smallest-window-containing-0-1-and-2--170637/1

class Solution:
    def smallestSubstring(self, s):
        counts = {'0': 0, '1': 0, '2': 0}
        left = 0
        answer = len(s) + 1
        for right, character in enumerate(s):
            counts[character] += 1
            while all(counts.values()):
                answer = min(answer, right - left + 1)
                counts[s[left]] -= 1
                left += 1
        return answer if answer <= len(s) else -1
