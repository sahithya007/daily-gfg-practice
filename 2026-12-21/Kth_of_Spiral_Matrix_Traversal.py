# Kth of Spiral Matrix Traversal (Medium)
# https://www.geeksforgeeks.org/problems/find-nth-element-of-spiral-matrix/1
class Solution:
    def findK(self, mat, k):
        top, bottom = 0, len(mat) - 1
        left, right = 0, len(mat[0]) - 1
        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                k -= 1
                if k == 0:
                    return mat[top][j]
            top += 1
            for i in range(top, bottom + 1):
                k -= 1
                if k == 0:
                    return mat[i][right]
            right -= 1
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    k -= 1
                    if k == 0:
                        return mat[bottom][j]
                bottom -= 1
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    k -= 1
                    if k == 0:
                        return mat[i][left]
                left += 1
        return -1
