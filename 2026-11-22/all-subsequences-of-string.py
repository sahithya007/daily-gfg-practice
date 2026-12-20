# All Subsequences of String
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/power-set4302/1
# Tests passed: 1112/1112

class Solution:
    def powerSet(self, s):
        res = []
        def dfs(i, cur):
            if i == len(s):
                res.append(cur)
                return
            dfs(i + 1, cur)
            dfs(i + 1, cur + s[i])
        dfs(0, '')
        return sorted(res)
