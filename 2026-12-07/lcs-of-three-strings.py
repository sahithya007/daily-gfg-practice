# LCS of Three Strings (Medium)
# https://www.geeksforgeeks.org/problems/lcs-of-three-strings0028/1
# Solved 2026-12-07 — Python 3

class Solution:
    def lcsOf3(self, s1, s2, s3):
        n, m, o = len(s1), len(s2), len(s3)
        prev = [[0] * (o + 1) for _ in range(m + 1)]
        for i in range(1, n + 1):
            curr = [[0] * (o + 1) for _ in range(m + 1)]
            a = s1[i - 1]
            for j in range(1, m + 1):
                b = s2[j - 1]
                prev_row = prev[j]
                prev_row_up = prev[j - 1]
                curr_row = curr[j]
                curr_row_up = curr[j - 1]
                for k in range(1, o + 1):
                    if a == b == s3[k - 1]:
                        curr_row[k] = prev_row_up[k - 1] + 1
                    else:
                        v = prev_row[k]
                        if curr_row_up[k] > v:
                            v = curr_row_up[k]
                        if curr_row[k - 1] > v:
                            v = curr_row[k - 1]
                        curr_row[k] = v
            prev = curr
        return prev[m][o]
