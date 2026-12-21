# Hollow Right Angle Triangle Pattern (Easy)
# https://www.geeksforgeeks.org/problems/right-angle-triangle-2-1605689820--102106/1
class Solution:
    def printPattern(self, n: int) -> None:
        for i in range(1, n + 1):
            if i == 1:
                print("*")
            elif i == n:
                print("* " * n)
            else:
                print("*" + "  " * (i - 2) + " *")
