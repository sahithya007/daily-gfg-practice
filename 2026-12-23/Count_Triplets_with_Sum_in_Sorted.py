# Count Triplets with Sum in Sorted (Medium)
# https://www.geeksforgeeks.org/problems/count-all-triplets-with-given-sum-in-sorted-array/1
class Solution:
    def countTriplets(self, arr, target):
        n = len(arr)
        count = 0
        for i in range(n - 2):
            left, right = i + 1, n - 1
            while left < right:
                total = arr[i] + arr[left] + arr[right]
                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                elif arr[left] == arr[right]:
                    m = right - left + 1
                    count += m * (m - 1) // 2
                    break
                else:
                    left_count = 1
                    while arr[left + left_count] == arr[left]:
                        left_count += 1
                    right_count = 1
                    while arr[right - right_count] == arr[right]:
                        right_count += 1
                    count += left_count * right_count
                    left += left_count
                    right -= right_count
        return count
