# Multiplication Table (Easy)
# https://www.geeksforgeeks.org/problems/multiplication-table/1

n = int(input())
print(' '.join(str(n * i) for i in range(1, 11)))
