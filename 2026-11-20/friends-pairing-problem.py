# Friends Pairing Problem
# Difficulty: Medium
# GFG: https://www.geeksforgeeks.org/problems/friends-pairing-problem5425/1
# Topic: Modular Arithmetic, Recursion
# Tests passed: 18/18

class Solution:
    def countFriendsPairings(self, n: int) -> int:
        if n <= 2:
            return n
        prev2, prev1 = 1, 2
        for i in range(3, n + 1):
            curr = prev1 + (i - 1) * prev2
            prev2, prev1 = prev1, curr
        return prev1
