# Substrings with K Distinct
# Difficulty: Medium | Topic: Sliding Window / Strings
# GFG: https://www.geeksforgeeks.org/problems/count-number-of-substrings4528/1
# Solved: 2026-11-14 | Status: Accepted, 1117/1117 tests | Language: Python 3

class Solution:
    def countSubstr(self, s, k):
        def at_most(limit):
            if limit <= 0:
                return 0
            cnt = [0] * 26
            distinct = 0
            left = 0
            total = 0
            for right, ch in enumerate(s):
                idx = ord(ch) - 97
                if cnt[idx] == 0:
                    distinct += 1
                cnt[idx] += 1
                while distinct > limit:
                    idx_l = ord(s[left]) - 97
                    cnt[idx_l] -= 1
                    if cnt[idx_l] == 0:
                        distinct -= 1
                    left += 1
                total += right - left + 1
            return total
        return at_most(k) - at_most(k - 1)
