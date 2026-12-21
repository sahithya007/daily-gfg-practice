# Inverted Triangle of Stars (Easy)
# https://www.geeksforgeeks.org/problems/inverted-triangle-of-stars0110/1
n = int(input())
for i in range(n):
    print(' ' * i + '*' * (2 * (n - i) - 1))
