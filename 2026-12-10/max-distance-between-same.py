# Max Distance Between Same (Easy)
# https://www.geeksforgeeks.org/problems/max-distance-between-same-elements/1

class Solution:
    def maxDistance(self, arr):
        first = {}
        answer = 0
        for index, value in enumerate(arr):
            if value in first:
                answer = max(answer, index - first[value])
            else:
                first[value] = index
        return answer
