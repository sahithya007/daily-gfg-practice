# Meeting Rooms (Easy)
# https://www.geeksforgeeks.org/problems/attend-all-meetings/1
class Solution:
    def canAttend(self, arr: list[list[int]]) -> bool:
        arr.sort()
        for i in range(1, len(arr)):
            if arr[i][0] < arr[i - 1][1]:
                return False
        return True
