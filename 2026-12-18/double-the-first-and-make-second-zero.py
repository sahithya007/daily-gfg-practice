# Double the First and Make Second Zero (Easy)
# https://www.geeksforgeeks.org/problems/ease-the-array0633/1
class Solution:
    def modifyArray(self, arr):
        for i in range(len(arr) - 1):
            if arr[i] != 0 and arr[i] == arr[i + 1]:
                arr[i] *= 2
                arr[i + 1] = 0
        result = [x for x in arr if x != 0]
        result.extend([0] * (len(arr) - len(result)))
        return result
