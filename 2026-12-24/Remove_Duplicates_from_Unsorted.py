# Remove Duplicates from Unsorted (Easy)
# https://www.geeksforgeeks.org/problems/remove-duplicates-from-unsorted-array4141/1
class Solution:
    def removeDuplicate(self, arr):
        seen = set()
        result = []
        for x in arr:
            if x not in seen:
                seen.add(x)
                result.append(x)
        return result
