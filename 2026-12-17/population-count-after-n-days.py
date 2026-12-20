# Population Count After n Days (Easy)
# https://www.geeksforgeeks.org/problems/chicks-in-a-zoo1159/1
# Python 3 — accepted on GeeksforGeeks, 2026-12-17

class Solution:
    def countPopulation(self, n: int) -> int:
        births = [0] * (n + 1)
        births[1] = 1
        total = 1
        for day in range(2, n + 1):
            if day - 6 >= 1:
                total -= births[day - 6]
            births[day] = 2 * total
            total += births[day]
        return total
