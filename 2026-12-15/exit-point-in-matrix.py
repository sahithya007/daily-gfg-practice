# Exit Point in Matrix (Medium)
# https://www.geeksforgeeks.org/problems/exit-point-in-a-matrix0905/1

class Solution:
    def exitPoint(self, mat):
        rows, cols = len(mat), len(mat[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        direction = 0
        row, col = 0, 0
        while True:
            if mat[row][col] == 1:
                mat[row][col] = 0
                direction = (direction + 1) % 4
            next_row = row + directions[direction][0]
            next_col = col + directions[direction][1]
            if not (0 <= next_row < rows and 0 <= next_col < cols):
                return [row, col]
            row, col = next_row, next_col
