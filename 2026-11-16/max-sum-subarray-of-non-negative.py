# Max Sum Subarray of Non-Negative
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/maximum-sub-array5443/1
# Solved: 2026-11-16 | Status: Accepted, 1112/1112 tests (second attempt; first attempt returned -1 for all-negative input and the GFG driver failed on it, so the accepted code returns [-1] instead) | Language: Python 3

class Solution:
    def findSubarray(self, arr):
        best_sum = -1
        best_start = 0
        best_len = 0
        cur_sum = 0
        cur_start = 0
        cur_len = 0
        found = False
        for i, x in enumerate(arr):
            if x < 0:
                if cur_len > 0:
                    if not found or cur_sum > best_sum or (cur_sum == best_sum and cur_len > best_len):
                        best_sum, best_start, best_len = cur_sum, cur_start, cur_len
                        found = True
                    cur_sum = 0
                    cur_len = 0
                continue
            if cur_len == 0:
                cur_start = i
            cur_sum += x
            cur_len += 1
        if cur_len > 0:
            if not found or cur_sum > best_sum or (cur_sum == best_sum and cur_len > best_len):
                best_sum, best_start, best_len = cur_sum, cur_start, cur_len
                found = True
        if not found:
            return [-1]
        return arr[best_start:best_start + best_len]
