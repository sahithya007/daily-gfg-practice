# Seating Arrangement (Easy)
# https://www.geeksforgeeks.org/problems/seating-arrangement--170647/1
class Solution:
    def canSeatAllPeople(self, k, seats):
        n = len(seats)
        for i in range(n - 1):
            if seats[i] == 1 and seats[i + 1] == 1:
                return False
        seated = 0
        for i in range(n):
            if seats[i] == 0 and (i == 0 or seats[i - 1] == 0) and (i == n - 1 or seats[i + 1] == 0):
                seats[i] = 1
                seated += 1
                if seated >= k:
                    return True
        return seated >= k
