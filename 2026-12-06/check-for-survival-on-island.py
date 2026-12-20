# Check for Survival on Island (Easy)
# https://www.geeksforgeeks.org/problems/check-if-it-is-possible-to-survive-on-island4922/1
# Solved 2026-12-06 — Python 3

class Solution:
    def minimumDays(self, S, N, M):
        total = S * M
        buys = (total + N - 1) // N
        food = 0
        days = 0
        remaining = buys
        for day in range(1, S + 1):
            if day % 7 != 0 and remaining > 0:
                food += N
                remaining -= 1
                days += 1
            if food < M:
                return -1
            food -= M
        return days
