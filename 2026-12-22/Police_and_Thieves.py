# Police and Thieves (Medium)
# https://www.geeksforgeeks.org/problems/police-and-thieves--141631/1
class Solution:
    def catchThieves(self, arr, k):
        police = [i for i, ch in enumerate(arr) if ch == 'P']
        thieves = [i for i, ch in enumerate(arr) if ch == 'T']
        i = j = caught = 0
        while i < len(police) and j < len(thieves):
            if abs(police[i] - thieves[j]) <= k:
                caught += 1
                i += 1
                j += 1
            elif thieves[j] < police[i]:
                j += 1
            else:
                i += 1
        return caught
